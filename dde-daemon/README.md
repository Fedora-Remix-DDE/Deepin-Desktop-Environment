# dde-daemon packaging notes

- Upstream: https://github.com/linuxdeepin/dde-daemon
- Source used by this spec: direct linuxdeepin upstream (6.3.2)
- Spec: `dde-daemon.spec`

## 补丁说明 / Patches

### Patch0: [`01-skip-policy-regeneration.patch`](01-skip-policy-regeneration.patch)

从 Makefile 的 `build` 依赖中移除 `ts_to_policy`，避免调用 Fedora 没有提供的
`deepin-policy-ts-convert`。spec 在构建前将 `misc/polkit-action/*.policy.in`
复制为 `.policy`，仍然安装 polkit 策略。

Removing `ts_to_policy` from the Makefile's `build` dependencies avoids
requiring `deepin-policy-ts-convert` on Fedora. The spec copies the shipped
`misc/polkit-action/*.policy.in` files to `.policy` before building, so
the polkit actions are still installed.

### Patch1: [`02-dde-api-6.3-wayland.patch`](02-dde-api-6.3-wayland.patch)

Treeland 键盘布局助手需要 `dde-api/wayland`，但上游 6.3.0 至 6.3.2 的 `go.mod`
仍指向没有这些包的旧快照。补丁把依赖更新到 `dde-api` 6.3.0 对应提交 `f37d43e22828`，
并同步 `go.sum`，使 Fedora 的 Go modules 构建能找到 Wayland 绑定。

6.3.0 adds the Treeland keyboard-layout helper, which imports the new
`github.com/linuxdeepin/dde-api/wayland` packages.  The upstream `go.mod`
in 6.3.0 through 6.3.2 still pins a 2026-05-11 dde-api snapshot from before
those packages existed; Deepin's Debian build uses `GO111MODULE=off` plus a
system `dde-api-dev`, so it does not hit the stale pin.  The patch points
the module at the dde-api 6.3.0 tag commit (`f37d43e22828`) and updates the
two `go.sum` lines.

### Patch2: [`03-bluetooth-headset-input.patch`](03-bluetooth-headset-input.patch)

上游 PR：<https://github.com/linuxdeepin/dde-daemon/pull/1365>（分支已 rebase 到上游 master `9efba109`，即 6.3.2）

WirePlumber 0.5 通过 `bluez_input.<device>` loopback 虚拟源暴露蓝牙耳机麦克风，
但 PipeWire-Pulse 不会给该虚拟源上报端口，而 dde-daemon 的输入切换、ready 判断和
控制中心活动端口显示都依赖声卡输入端口。补丁从声卡当前 profile 派生 BlueZ source
的端口列表和 `ActivePort`（例如 `headset-input`），并在 profile 变化时刷新。
同时修复 `SetBluetoothAudioMode()` 成功切换 profile 后仍返回错误的问题，并补充
对应单元测试。

WirePlumber 0.5 exposes the Bluetooth headset microphone through a
`bluez_input.<device>` loopback source with no per-source ports, while
dde-daemon's input switching and readiness checks expect the card's input
port. The patch derives the BlueZ source's ports/active port from the
card's active profile and refreshes them on profile changes. It also stops
`SetBluetoothAudioMode()` from returning an error after a successful
profile switch, and adds a unit test.

### WirePlumber configuration: [`bluetooth-autoswitch-off.conf`](bluetooth-autoswitch-off.conf)

安装到 `/etc/wireplumber/wireplumber.conf.d/bluetooth-autoswitch-off.conf`，关闭
WirePlumber 的蓝牙 profile 自动切换（与 Deepin 的 wireplumber 包自带配置一致）。
否则 WirePlumber 会在采集流结束后自动把耳机切回 A2DP，并与 dde-daemon 的手动
profile/端口切换互相冲突。

Installed to `/etc/wireplumber/wireplumber.conf.d/bluetooth-autoswitch-off.conf`
to disable WirePlumber's Bluetooth profile auto-switching, matching Deepin's
own WirePlumber package configuration. Otherwise WirePlumber restores A2DP
after capture stops and conflicts with dde-daemon's manual profile/port
switching.

## Build notes

The spec requires `deepin-power-control >= 2.0.1` to match the upstream Debian dependency.

**打包修复 / RPM integration:** 从 6.3.0-2 起，spec 安装上游 `debian/dde-daemon.tmpfiles`，
在服务启动前创建壁纸和头像缓存目录，解决 `ProtectSystem=strict` 下无法保存自定义图片的问题。

Since 6.3.0-2 the spec installs `debian/dde-daemon.tmpfiles` to create
`/var/cache/wallpapers` and `/var/cache/deepin/dde-daemon` before service
startup. This lets `ReadWritePaths` work under `ProtectSystem=strict`
when saving custom wallpapers and avatars.

The spec removes Fedora-incompatible GRUB and LightDM data. Upstream
6.3.0 ships the generated `treeland-input-manager` protocol file, so the
`generate-treeland-input-manager` Makefile target is unnecessary.
