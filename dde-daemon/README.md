# dde-daemon packaging notes

- Upstream: https://github.com/linuxdeepin/dde-daemon
- Source used by this spec: direct linuxdeepin upstream (6.3.1)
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

Treeland 键盘布局助手需要 `dde-api/wayland`，但上游 6.3.0 和 6.3.1 的 `go.mod`
仍指向没有这些包的旧快照。补丁把依赖更新到 `dde-api` 6.3.0 对应提交 `f37d43e22828`，
并同步 `go.sum`，使 Fedora 的 Go modules 构建能找到 Wayland 绑定。

6.3.0 adds the Treeland keyboard-layout helper, which imports the new
`github.com/linuxdeepin/dde-api/wayland` packages.  The upstream `go.mod`
in both 6.3.0 and 6.3.1 still pins a 2026-05-11 dde-api snapshot from before
those packages existed; Deepin's Debian build uses `GO111MODULE=off` plus a
system `dde-api-dev`, so it does not hit the stale pin.  The patch points
the module at the dde-api 6.3.0 tag commit (`f37d43e22828`) and updates the
two `go.sum` lines.

## Build notes

**打包修复 / RPM integration:** 从 6.3.0-2 起，spec 安装上游 `debian/dde-daemon.tmpfiles`，
在服务启动前创建壁纸和头像缓存目录，解决 `ProtectSystem=strict` 下无法保存自定义图片的问题。

Since 6.3.0-2 the spec installs `debian/dde-daemon.tmpfiles` to create
`/var/cache/wallpapers` and `/var/cache/deepin/dde-daemon` before service
startup. This lets `ReadWritePaths` work under `ProtectSystem=strict`
when saving custom wallpapers and avatars.

The spec removes Fedora-incompatible GRUB and LightDM data. Upstream
6.3.0 ships the generated `treeland-input-manager` protocol file, so the
`generate-treeland-input-manager` Makefile target is unnecessary.
