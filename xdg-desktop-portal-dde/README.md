# xdg-desktop-portal-dde packaging notes

Upstream: https://github.com/linuxdeepin/xdg-desktop-portal-dde
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**
Spec: `xdg-desktop-portal-dde.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced`, a Fedora/Treeland
> oriented fork of the DDE portal backend. It is not the direct
> `linuxdeepin/xdg-desktop-portal-dde` repository. The fork is pinned by
> commit in the spec.

Pinned commit: `8ee02b9005a47f0a7b7baefd0a4828ae713096f5` (`8ee02b90`),
packaged as `xdg-desktop-portal-dde 6.3.3-1.20261230git8ee02b90`.
The fork is rebased onto upstream `6.3.3` (`a610f538`) and keeps the upstream
`RemoteDesktop` portal and `Settings` GSettings passthrough. Upstream 6.3.3
closes the GBM render-node file descriptor when GBM device creation fails and
uses public inheritance for the cursor capture session.

## Build notes

The package provides the DDE XDG desktop portal backend used by the
`dde-desktop` group. The source is the Fedora Remix fork pinned by commit;
the package carries no local patches.

The source keeps Qt 6.8 compatibility. `QImage::flipped()` is used only on
Qt 6.9 and newer, with a `QImage::mirrored()` fallback for Qt 6.8. Building
the appearance observer requires TreelandProtocols 0.9.0 or newer.
Upstream 6.3.2 adds `gsettings-qt6` and `xkbcommon` build dependencies and a
runtime dependency on `gsettings-desktop-schemas`.

## Settings

`dde-portals.conf` selects DDE as the default backend. Upstream 6.3.2 exposes
`org.gnome.desktop.interface` and `org.gnome.desktop.wm.preferences` settings
from GSettings, and `dde-appearance` 6.3.2 synchronizes DDE appearance into
those keys. The fork additionally forwards `org.gnome.desktop.interface` `gtk-im-module`
so GTK 4 on Wayland does not fall back to the built-in `simple` module when
the settings portal omits the key (restoring input methods in GTK 4 apps),
keeps DDE native appearance authoritative for `org.freedesktop.appearance`
`color-scheme`/`accent-color`, coalesces palette updates, handles appearance
service replacements and Treeland appearance removal asynchronously, handles
empty `ReadAll` filters and malformed protocol values, splits colon-separated
`XDG_CURRENT_DESKTOP`, and exports the Notification portal in the Wayland
session.

The fork no longer maintains a second direct `xdg-desktop-portal-gtk` query
bridge; GTK settings follow the upstream GSettings passthrough path.

## 源码分支修复 / Source delta

以下改动来自固定在 [`8ee02b90`](https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced/commit/8ee02b9005a47f0a7b7baefd0a4828ae713096f5)
的源码分支，spec 没有另加补丁：

- 保留上游 6.3.3 的 RemoteDesktop portal，并补齐本地录屏重写与它的兼容接口
  （`Stream::output`、`AbstractPipeWireStream::captureSize()`、同步的
  `startStreamingOutput`/`stopStreaming(uint)` 兼容入口），保持录屏会话行为一致。
- 保留上游 6.3.3 的 GSettings Settings 透传和 `dde-appearance` 同步，并透传
  `gtk-im-module`，避免 GTK4 Wayland 应用因 portal 缺少该键而回退到内置
  `simple` 模块导致输入法完全失效；仅保留本地的原生外观可靠性修复、服务重启/延迟回复
  处理、空 `ReadAll` 过滤、Treeland 协议移除回退和 Wayland Notification 导出。
- 截图授权流程、混合 DPI/分数缩放截图、XWayland 截图与 PipeWire 录屏格式协商、
  sealed memfd、帧事务、源选择和会话生命周期修复。
- `ListShortcuts` 过滤已失效的历史绑定，避免 Chromium/Electron 应用重新登录后跳过注册。
  同一请求内的按键冲突由 [dde-services](../dde-services/README.md) 处理。
