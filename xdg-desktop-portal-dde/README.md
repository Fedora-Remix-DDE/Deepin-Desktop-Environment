# xdg-desktop-portal-dde packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `xdg-desktop-portal-dde.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced`, a Fedora/Treeland
> oriented fork of the DDE portal backend. It is not the direct
> `linuxdeepin/xdg-desktop-portal-dde` repository. The fork is pinned by
> commit in the spec.

Pinned commit: `3e267cd209c1188f03199efe807b109a640b3d14` (`3e267cd`),
packaged as `xdg-desktop-portal-dde 1.1.12-4.20261209git3e267cd`.

## Build notes

The package provides the DDE XDG desktop portal backend used by the
`dde-desktop` group. The source is the Fedora Remix fork pinned by commit;
the package carries no local patches.

## Source delta

The fork carries more than the shortcut fix; its own commits cover:

- Settings portal routing to `xdg-desktop-portal-gtk` (the DDE backend does
  not implement `org.freedesktop.impl.portal.Settings`);
- screencast PipeWire buffer flags and spec-compliant capture;
- hardened screenshot capture and the consent flow;
- `ListShortcuts` filtering of inactive persisted shortcuts (`3e267cd`).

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
