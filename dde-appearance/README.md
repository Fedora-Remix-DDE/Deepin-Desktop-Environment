# dde-appearance packaging notes

Upstream: https://github.com/linuxdeepin/dde-appearance  
Source used by this spec: direct linuxdeepin upstream (6.2.2)  
Spec: `dde-appearance.spec`

## Patches

### `01-gtk-wayland-settings.patch`
On Fedora's Treeland session the GTK theme, icon theme, cursor, fonts and
font size must be exported to the standard GTK/GNOME settings targets, not
only to Deepin's own DConfig keys. The patch adds the Treeland-only
synchronisation path and uses `QGSettings` to write those targets. Without it
GTK applications keep Fedora's default look while the DDE control center
reports the Deepin theme as active.

## Build notes

The patch is guarded by `utils::isTreeland()`, so the X11/deepin-wm path is
unchanged.
