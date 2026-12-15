# xdg-desktop-portal-dde packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `xdg-desktop-portal-dde.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced`, a Fedora/Treeland
> oriented fork of the DDE portal backend. It is not the direct
> `linuxdeepin/xdg-desktop-portal-dde` repository. The fork is pinned by
> commit in the spec.

Pinned commit: `27f0f737c154e70ca710dbba61dc7f0efac62f52` (`27f0f73`),
packaged as `xdg-desktop-portal-dde 6.3.0-1.20261215git27f0f73`.
This is upstream `xdg-desktop-portal-dde` 6.3.0 plus the Fedora Remix
capture, settings and shortcut commits.

## Build notes

The package provides the DDE XDG desktop portal backend used by the
`dde-desktop` group. The source is the Fedora Remix fork pinned by commit;
the package carries no local patches.

The source keeps Qt 6.8 compatibility. `QImage::flipped()` is used only on
Qt 6.9 and newer, with a `QImage::mirrored()` fallback for Qt 6.8.

## Source delta

The fork carries more than the shortcut fix; its own commits cover:

- Settings portal routing to `xdg-desktop-portal-gtk` (the DDE backend does
  not implement `org.freedesktop.impl.portal.Settings`);
- asynchronous, cancelable ScreenCast startup and spec-compliant PipeWire
  capture;
- hardened screenshot capture and the consent flow;
- multi-display screenshots with integer and fractional scaling;
- `PickColor`, Wayland Notification export and bounded Access-dialog
  withdrawal synchronization;
- `ListShortcuts` filtering of inactive persisted shortcuts (`27f0f73`).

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
