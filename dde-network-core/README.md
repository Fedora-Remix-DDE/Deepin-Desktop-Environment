# dde-network-core packaging notes

- Upstream: https://github.com/linuxdeepin/dde-network-core
- Source used by this spec: direct linuxdeepin upstream (6.3.3)
- Spec: `dde-network-core.spec`

## 补丁说明 / Patches

### Patch0: [`01-skip-dss-plugin.patch`](01-skip-dss-plugin.patch)

为依赖 `dde-session-shell` 的锁屏网络插件增加 `BUILD_DSS_PLUGIN` 开关，默认开启。
Fedora 使用 DDM/Treeland，spec 传入 `OFF`，避免缺少 DSS 依赖时构建失败。
控制中心和任务栏网络插件仍正常构建。

The DSS (lock screen) network plugin is only useful with `dde-session-shell`,
which Fedora does not build. The patch makes the subdirectory optional
(`BUILD_DSS_PLUGIN`, default ON for upstream) and the spec passes `OFF`, so
the build can keep the control center and dock plugins without that dependency.

### Patch1: [`02-has-secret-polkit-fallback.patch`](02-has-secret-polkit-fallback.patch)

上游 6.3.3 新增的 `hasSecret()` 只接受由闭源 `deepin-security-loader` 通过
`SetAllowCaller` 注册的 D-Bus 调用者。Fedora 没有该组件，未注册的普通用户
调用会被拒绝，`VPNParametersChecker` 会把已保存的 VPN 误判为缺少密钥并只
打开配置页。补丁保留 allow-caller 白名单为快路径，对未注册调用者回退到
Polkit action `com.deepin.dde.network.has-secret`（仅当前活动本地会话
允许，inactive/any 拒绝），并新增对应策略项。上游 PR 见
<https://github.com/linuxdeepin/dde-network-core/pull/699>。

`hasSecret()` in upstream 6.3.3 only accepts callers registered through
`SetAllowCaller` by the closed-source `deepin-security-loader`.  That service
is not available on Fedora, so unregistered callers were always denied and
`VPNParametersChecker` treated saved VPN connections as incomplete.  The patch
keeps the allow-caller registry as the fast path and falls back to Polkit
action `com.deepin.dde.network.has-secret` (active local sessions allowed,
inactive/any denied), mirroring the dde-daemon security-loader fallback.
Upstream PR: <https://github.com/linuxdeepin/dde-network-core/pull/699>.

### Patch2: [`03-initialize-network-active.patch`](03-initialize-network-active.patch)

`NetStatus` 构造函数漏初始化 `m_networkActive` 与 `m_hoverType`。启动时
`doUpdateStatus()` 在 `updateQuick()` 赋值前发出 `hasDeviceChanged`，
`NetworkPlugin::itemWidget()` 同步创建快捷面板并读取未初始化的
`m_networkActive`。Clang 把 `setActive(bool)` 优化为 `7 + 5 * active`，
垃圾字节被算成非法 `QPalette::ColorRole`，导致 `QPalette::brush()` 越界并让
`dock-network-plugin` 在 `QuickButton::initStyleOption()` 中崩溃。补丁在
构造函数初始化列表中将 `m_networkActive` 设为 `false`、`m_hoverType` 设为
`HoverType::Network`。上游 PR 见
<https://github.com/linuxdeepin/dde-network-core/pull/700>。

`NetStatus` left `m_networkActive` and `m_hoverType` uninitialized. On tray
startup `doUpdateStatus()` emitted `hasDeviceChanged` before `updateQuick()`
assigned `m_networkActive`, and `NetworkPlugin::itemWidget()` synchronously
created the quick panel and read the uninitialized bool. Clang compiles
`setActive(bool)` as `7 + 5 * active`; a garbage byte produced an invalid
`QPalette::ColorRole` and `QPalette::brush()` read out of bounds, crashing
`dock-network-plugin` in `QuickButton::initStyleOption()`. The patch
initializes `m_networkActive(false)` and `m_hoverType(HoverType::Network)` in
the constructor initializer list. Upstream PR:
<https://github.com/linuxdeepin/dde-network-core/pull/700>.

### Patch3: [`04-stop-default-bus-registration.patch`](04-stop-default-bus-registration.patch)

6.3.3 的 `ServiceFactory::createServiceObject()` 在 `deepin-service-manager`
加载插件时，额外对默认系统总线连接调用了
`QDBusConnection::systemBus().registerService("org.deepin.dde.Network1")`。
`deepin-service-manager` 实际是在独立的命名连接
（`connectToBus(SystemBus, policy->name)`）上注册插件对象并占用服务名；
默认连接先抢走服务名后，命名连接上的 `registerService()` 失败，客户端
访问 `org.deepin.dde.Network1` 时会落到没有任何对象的默认连接，导致
`/org/deepin/dde/Network1`、`/org/deepin/service/SystemNetwork` 全部返回
`UnknownObject`。控制中心点击网卡开关时先把 `enabledable` 置为 `false`，
随后 `EnableDevice` 调用失败且没有 `DeviceEnabled` 信号返回，开关永远无法
恢复，表现为按钮卡住、NetworkManager 也没收到关闭 Wi-Fi 的请求。6.3.2 在
这两处误写成 `org.deepin.dde.Network10`，因而掩盖了问题；补丁删除这两处
冗余的服务名注册，让命名连接按设计持有服务名。上游 PR 见
<https://github.com/linuxdeepin/dde-network-core/pull/702>。

In 6.3.3 `ServiceFactory::createServiceObject()` additionally called
`QDBusConnection::systemBus().registerService("org.deepin.dde.Network1")`
while `deepin-service-manager` was loading the plugin. The service manager
registers the plugin objects and claims the service name on a dedicated
named connection created with `connectToBus(SystemBus, policy->name)`.
Because the default system bus connection claimed the name first, the
manager's later `registerService()` failed and clients reached a connection
without any objects: `/org/deepin/dde/Network1` and
`/org/deepin/service/SystemNetwork` all returned `UnknownObject`. When the
control center Wi-Fi switch was clicked, `enabledable` was set to `false`
first; the `EnableDevice` call then failed without emitting `DeviceEnabled`,
leaving the switch stuck and NetworkManager without any radio-control
request. 6.3.2 had a typo (`org.deepin.dde.Network10`) in these two spots
that masked the regression. The patch removes both redundant service-name
registrations so the named connection owns the name as intended. Upstream
PR: <https://github.com/linuxdeepin/dde-network-core/pull/702>.

## Build notes

6.3.3 installs two new files: `/etc/NetworkManager/conf.d/20-keyfile-crypto-dbus.conf`
and `%{_datadir}/dde-control-center/permission-interfaces/org.deepin.system-network.json`,
both packaged by the spec.  The crypto-dbus configuration references the
`org.deepin.dde.Uadp1` service provided by dde-daemon; stock Fedora
NetworkManager does not implement the Deepin-specific `crypto-dbus-*` keyfile
options, so they are ignored there.

**上游已修复 / Fixed upstream:** 6.3.0 已包含标准 NetworkManager 兼容逻辑，
Fedora 只需设置 `-DENABLE_DEEPIN_NMQT=OFF`，不再应用 `02-nm-api-compat.patch`。

Upstream 6.3.0 merged the stock-NetworkManager compatibility work: the
`ENABLE_DEEPIN_NMQT` build switch and the `addAndActivateConnection2Compat` /
`compatReapplyFlags` helpers are now in the upstream tree, so the old
`02-nm-api-compat.patch` is gone.  The Fedora spec still passes
`-DENABLE_DEEPIN_NMQT=OFF` and keeps the optional DSS plugin disabled.
The dock network plugin and the secret dialog are installed normally.
