# xdg-desktop-portal-dde packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `xdg-desktop-portal-dde.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced`, a Fedora/Treeland
> oriented fork of the DDE portal backend. It is not the direct
> `linuxdeepin/xdg-desktop-portal-dde` repository. The fork is pinned by
> commit in the spec.

## Build notes

The package provides the DDE XDG desktop portal backend used by the
`dde-desktop` group. The fork is the main delta; local patches are kept
separate and documented here.

## Local patches

- `01-fix-list-shortcuts-inactive.patch`: do not return enabled-but-inactive
  records from `GlobalShortcutsController::ListShortcuts`.

  Chromium/Electron applications such as Bilibili call `ListShortcuts` before
  `BindShortcuts` and treat a returned shortcut ID as already registered. After
  logout/relogin the persistent portal store still has the ID enabled, but its
  runtime session reference is gone (`active=false`). Returning that record
  made the application skip `BindShortcuts`, so the shortcut stayed unbound
  for the new session. Filter inactive history and keep a regression test for
  this case.
