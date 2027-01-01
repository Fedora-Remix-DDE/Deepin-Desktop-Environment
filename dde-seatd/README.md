# dde-seatd packaging notes

Upstream: https://github.com/linuxdeepin/dde-seatd  
Source used by this spec: direct linuxdeepin upstream (tag `0.9.3-3`, RPM version `0.9.3`)

Spec: `dde-seatd.spec`

## 补丁说明 / Patches

### Patch0: [`01-hold-group-vt-fd.patch`](01-hold-group-vt-fd.patch)

为每个分组虚拟终端（VT）保留打开的 `tty_fd`，在释放分组或销毁 seat 时恢复终端状态并关闭。
这样 logind 就不会把合成器的 VT 误判为空闲并启动 `kmsconvt`，
避免键盘模式被重置后按 `Alt+F4` 意外切换到 tty4。

seatd normally opens the grouped VT only while switching it and then closes
the fd. systemd-logind uses the VT's open count to decide whether the VT is
busy; with the fd closed it starts `autovt@ttyN`/`kmsconvt` on the compositor
VT. TTYReset then restores kernel keyboard mode and re-enables VT switching,
so Alt+F4 can escape to another VT. The patch keeps the fd open for the
lifetime of the grouped VT and closes it on seat/group destruction.

### Patch1: [`02-wait-for-client-exit-before-vt-restore.patch`](02-wait-for-client-exit-before-vt-restore.patch)

把 client 清理改成与 logind `session_drop_controller()` 相同的异步生命周期：
libseat socket 断开时只标记 client 已断开并关闭连接，把 client 的 pidfd 注册到
seatd poller；**不阻塞事件循环，也不在超时后永久跳过 VT 恢复**。等 client 进程真正
退出（pidfd 可读）后，再按顺序关闭该 client 的 DRM/input 设备 fd（drop DRM master），
恢复它拥有的所有 grouped VT 和基础 VT，最后释放 client。`vt_close_fd()` 的 ioctl
顺序也改成 logind `vt_restore()` 的 `KD_TEXT` → 键盘重置 → `VT_AUTO`，避免中途失败
留下 `VT_AUTO + KD_GRAPHICS` 的坏状态。

这覆盖正常 SIGTERM、崩溃和 SIGKILL：只要 compositor 进程退出，dde-seatd 就会在事件
循环中完成清理；dde-seatd 自身关机时如果还有 VT-bound seat client（或正在等待 pidfd），
会继续处理事件直到它的清理完成再退出，不会在 compositor 仍存活时抢着切 `KD_TEXT`。

The patch gives dde-seatd a logind-like asynchronous controller teardown.
When the libseat socket disconnects, the client is marked disconnected and its
pidfd is registered with the poller; the event loop is not blocked and VT
restoration is never skipped on timeout. Once the client process really exits,
its DRM/input fds are closed (dropping DRM master), all owned grouped and base
VTs are restored, and only then is the client freed. `vt_close_fd()` uses
logind's `vt_restore()` ioctl order (`KD_TEXT` -> keyboard reset -> `VT_AUTO`) so
an interrupted restore cannot leave the broken `VT_AUTO + KD_GRAPHICS` state.
This handles graceful SIGTERM, crashes and SIGKILL alike; during dde-seatd
shutdown the event loop stays alive while VT-bound seat clients (or pending
pidfd cleanups) remain, so cleanup completes before the daemon exits.

## Build notes

This is a runtime correctness fix for Fedora's logind/kmscon combination. It
does not change the seatd protocol.
