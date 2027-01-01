# ddm packaging notes

Upstream: https://github.com/linuxdeepin/ddm  
Source used by this spec: direct linuxdeepin upstream (0.5.1)  
Spec: `ddm.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-kmscon-conflict.patch`](01-fedora-kmscon-conflict.patch)

把 DDM 初始虚拟终端上的 `kmsconvt@tty${DDM_INITIAL_VT}.service` 加入 `Conflicts=`
和 `After=`，与 `getty` 同样处理，避免图形登录界面和 Fedora 的控制台同时占用一个 VT。

Fedora can run `kmsconvt@ttyN` as the autovt on the display-manager VT. DDM
only conflicted with `getty@ttyN`, so both could own the VT. The patch adds
`kmsconvt@tty${DDM_INITIAL_VT}.service` to `Conflicts=` and `After=`, matching
Fedora's console stack.

### Patch1: [`02-ddm-session-lifecycle.patch`](02-ddm-session-lifecycle.patch)

修复启动、切换终端和解锁时的三处会话状态误判：

- 先监听 DDM 套接字，再启动 Treeland，避免登录界面连接失败后退回独立锁屏。
- 不把未知 VT 默认归给 `dde` 登录界面，避免切换会话时向旧合成器误发 `switchToGreeter()`。
- 区分 PAM 认证失败和认证成功后会话已经结束，避免密码正确却提示“密码错误”。

The patch fixes three session transitions:

- `DisplayManager::findUserByVt()` no longer defaults every unknown VT to the
  `dde` greeter.  The old unconditional fallback made
  `findTreelandUserByVt()` classify every Treeland VT as a greeter VT and send
  `switchToGreeter()` to the old compositor during login/logout VT changes.
- `Display::unlock()` only reports `loginFailed` when PAM authentication
  fails.  A correct password with no active session is not a wrong password;
  it must not make the greeter display "Password is incorrect".
- `Display::start()` starts the DDM socket server before Treeland, so Treeland
  cannot miss the greeter socket during startup and fall back to a standalone
  lock screen.

### Patch2: [`03-restart-treeland-on-logout.patch`](03-restart-treeland-on-logout.patch)

注销只结束 logind 会话会留下 `user@UID.service` 中的桌面进程，导致旧锁屏重新出现、
登录界面无法恢复。补丁按 UID 清理会话和用户服务，确认进程退出后再释放分组 VT。
其他用户仍在线时保留共享的 Treeland，允许他们继续切换 VT。

最后一个用户注销时，DDM 先停止旧合成器，清理会话，再查询并切回登录界面的实际 VT，
重置服务启动限制并等待新 Treeland 连上套接字。重启合成器期间忽略过渡状态产生的切换和登录请求；
系统关机或重启时跳过此流程，并且不提前销毁 grouped VT，由 dde-seatd 在 Treeland 的
libseat 客户端随 treeland.service 退出时统一清理。

After the last Treeland user logs out, DDM must show the greeter on the
greeter VT instead of leaving the old user session as the active compositor
session.  `TerminateSession()` only kills the logind `session-N.scope`, while
`dde-shell`, `dde-session-daemon`, `dde-application-manager` and the rest of
DDE run under `user@UID.service`.

The logout sequence is:

- stop `treeland.service` **before** terminating the session, so the old
  compositor cannot paint its lock screen when `SessionRemoved` arrives;
- wait until `treeland.service` is really inactive;
- call logind `TerminateSession()`, then escalate to `TerminateUser()` and
  `KillUser(..., SIGKILL)` for any remaining processes;
- stop `user@UID.service` directly if it is still active;
- wait until the old logind session is gone and `user@UID.service` is no
  longer active/activating/deactivating;
- reset `treeland.service` failed/start-limit state, start a fresh Treeland
  on the greeter VT and wait for its socket connection.  `dde-seatd` does not
  broadcast `vtChanged` while no libseat client (Treeland) is attached, so
  DDM also queries and polls the real active VT instead of waiting only for
  that signal;
- ignore VT-driven `switchToGreeter()`/`switchToUser()` calls and
  login/autologin during teardown/restart, since no authentication has been
  attempted;
- skip the teardown and restart while the system is shutting down or
  rebooting, and leave grouped VT destruction to dde-seatd when Treeland's
  libseat client exits with treeland.service; tearing the grouped VT down
  earlier would switch the active VT back to text mode while Treeland is
  still painting, flashing fbcon and breaking the shutdown display sequence.

For a logout initiated by DDE itself (for example
`SessionManager1.RequestLogout()`), DDM sees the session end and performs the
same teardown before starting Treeland.

Multi-user sessions are handled independently: each logging-out UID gets a
per-user `TerminateSession` -> `TerminateUser` -> `KillUser` -> `StopUnit`
teardown and its grouped VT is removed when that UID is gone.  Other UIDs are
neither killed nor blocked, and their VT switches are still processed.
Treeland itself is stopped/restarted only when the last opened Treeland
session is gone.

### Patch3: [`04-event-driven-shutdown-state.patch`](04-event-driven-shutdown-state.patch)

把 `systemIsShuttingDown()` 从同步查询 systemd `SystemState` 和 logind
`PreparingForShutdown` 属性改成事件驱动的缓存状态：DDM 启动时异步订阅 logind
`PrepareForShutdown(bool)` 信号，并异步查询一次初始状态；DDM 自己调用 logind
`PowerOffWithFlags`/`RebootWithFlags` 成功后也会在本地立即标记关机。关机期间
`sessionFinished`、logout teardown 和 per-UID logout 轮询直接读取缓存，不再在关机
事务中同步调用 D-Bus property，避免 DDM 卡在会话结束处理里，也不再依赖
`PreparingForShutdown` 在真正执行关机后变为 false 的瞬时语义。

`systemIsShuttingDown()` now uses an event-driven cached state instead of
synchronous systemd `SystemState` / logind `PreparingForShutdown` property
queries. DDM subscribes to the logind `PrepareForShutdown(bool)` signal
asynchronously at startup, performs one asynchronous initial query, and marks
shutdown locally as soon as its own logind `PowerOffWithFlags`/`RebootWithFlags`
request succeeds. Session-finished handling, logout teardown and per-UID
logout polling read this cached state, so they cannot block on D-Bus during
the shutdown transaction or rely on the transient `PreparingForShutdown`
property after the action starts executing.

On the same shutdown paths DDM immediately forces `treeland.service` down:
after the logind power action is accepted (or when the external
`PrepareForShutdown` signal arrives), it queues `StopUnit("treeland.service",
"replace")` so `Restart=on-failure` cannot restart it, then calls
`KillUnit("treeland.service", "all", SIGKILL)`. Treeland has no SIGTERM
handler and its systemd unit gives the compositor and its children realtime
priorities; removing the whole cgroup before systemd stops user services both
avoids the shutdown-time starvation window and lets dde-seatd's pidfd cleanup
hand the VT back to the text console before shutdown messages.

DDM 在关机被 logind 接受后（自身请求成功，或收到外部 `PrepareForShutdown` 信号）
立即强制停掉 `treeland.service`：先排队 `StopUnit(..., "replace")` 防止
`Restart=on-failure` 拉起，再 `KillUnit(..., "all", SIGKILL)` 杀掉整个 unit cgroup。
Treeland 没有 SIGTERM handler，且其 unit 给整个进程树设置了实时调度；在 systemd
停止用户服务前移除它，既避开关机早期调度饥饿窗口，也让 dde-seatd 的 pidfd 清理在
关机信息输出前把 VT 交还文本控制台。

## Build notes / 构建说明

DDM is the recommended display manager for the DDE Wayland session. The
patches are Fedora VT integration and session-lifecycle fixes.

`ddm.spec` 声明 `Provides: service(graphical-login)`。Anaconda 的
`ConfigureSystemdDefaultTargetTask` 会在目标 RPM 数据库查询该能力；缺少它时
Fedora 45 即使在 Live 镜像里启用了 DDM，也会在安装收尾强制写入
`multi-user.target`。保留该 Provides 后，Anaconda 通过标准发现契约选择
`graphical.target`，安装后冷启动会进入 DDM。

The package declares `Provides: service(graphical-login)` so Anaconda's
`ConfigureSystemdDefaultTargetTask` discovers DDM as the graphical login
manager and selects `graphical.target` for the installed system. The package
was rebuilt for Fedora 45 x86_64 and aarch64 as `ddm-0.5.0-20.fc45`.

## 0.5.1 notes

Upstream 0.5.1 adds an asynchronous dde-seatd control-socket reconnect, pidfd
session signaling, helper shutdown/SIGHUP cleanup, and `Before=treeland.service`.
`01-fedora-kmscon-conflict.patch` was refreshed for the new unit context. The
session lifecycle patches (02, 03 and 04) still apply and build against 0.5.1;
the package build disables upstream tests with `-DBUILD_TESTING=OFF`.  The
patches overlap with the new upstream async reconnect/pidfd code and should be
reviewed before any upstream submission.
