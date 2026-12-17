# xdg-desktop-portal-dde packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `xdg-desktop-portal-dde.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced`, a Fedora/Treeland
> oriented fork of the DDE portal backend. It is not the direct
> `linuxdeepin/xdg-desktop-portal-dde` repository. The fork is pinned by
> commit in the spec.

Pinned commit: `9deff600dfed26bb6c9d2339ccb804dc10a93ce3` (`9deff60`),
packaged as `xdg-desktop-portal-dde 6.3.0-2.20261216git9deff60`.
Upstream `master` at `38fd782` includes both Settings changes since 6.3.0.
The fork carries four downstream commits on top of that revision.

## Build notes

The package provides the DDE XDG desktop portal backend used by the
`dde-desktop` group. The source is the Fedora Remix fork pinned by commit;
the package carries no local patches.

The source keeps Qt 6.8 compatibility. `QImage::flipped()` is used only on
Qt 6.9 and newer, with a `QImage::mirrored()` fallback for Qt 6.8. Building
the appearance observer requires TreelandProtocols 0.9.0 or newer.

## Settings

`dde-portals.conf` selects DDE for Settings. Upstream uses
`treeland_appearance_v1` on Wayland and `org.deepin.dde.Appearance1` on X11
for `color-scheme` and `accent-color`, with the Qt palette as a fallback.

Keep `xdg-desktop-portal-gtk` installed. DDE queries its backend directly
for missing settings such as contrast, GTK and icon themes, fonts, cursor
settings and the window button layout used by sandboxed GTK applications.
Selecting both backends in `dde-portals.conf` would forward conflicting
appearance signals even though reads prefer DDE.

## 源码分支修复 / Source delta

以下改动来自固定在 [`9deff60`](https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced/commit/9deff600dfed26bb6c9d2339ccb804dc10a93ce3)
的源码分支，spec 没有另加补丁：

- DDE Settings 只向 GTK 后端补查缺少的设置，避免明暗模式和强调色的信号互相冲突。
  同时处理空的 `ReadAll` 过滤条件、异步回复以及外观服务或协议重新连接。
- 录屏启动改为异步且可取消，避免首帧录入选择器；改进 PipeWire 协商和缓冲区回退。
- 截图统一等待各显示器就绪，正确拼接不同整数或分数缩放比例的画面，并改进授权流程。
- 补齐 `PickColor` 和 Wayland 通知接口，限制撤回授权对话框时的等待时间。
- `ListShortcuts` 过滤已失效的历史绑定，避免 Chromium/Electron 应用重新登录后跳过注册。
  同一请求内的按键冲突由 [dde-services](../dde-services/README.md) 处理。

The fork carries more than the shortcut fix; its own commits cover:

- GTK compatibility for native Settings, empty `ReadAll` filters, asynchronous
  appearance queries and recovery after a service or protocol disappears;
- asynchronous, cancelable ScreenCast startup and spec-compliant PipeWire
  capture;
- hardened screenshot capture and the consent flow;
- multi-display screenshots with integer and fractional scaling;
- `PickColor`, Wayland Notification export and bounded Access-dialog
  withdrawal synchronization;
- `ListShortcuts` filtering of inactive persisted shortcuts (`9deff60`).

## GlobalShortcuts: `ListShortcuts` must not list inactive records

`GlobalShortcutsController::ListShortcuts` no longer returns
enabled-but-inactive records from the persistent store.

Chromium/Electron applications such as Bilibili call `ListShortcuts` before
`BindShortcuts` and treat a returned shortcut ID as already registered. After
logout/relogin the persistent portal store still has the ID enabled, but its
runtime session reference is gone (`active=false`). Returning that record
made the application skip `BindShortcuts`, so the shortcut stayed unbound
for the new session. The fork commit filters inactive history and adds the
`listBeforeBindOmitsInactiveHistory()` regression test.
