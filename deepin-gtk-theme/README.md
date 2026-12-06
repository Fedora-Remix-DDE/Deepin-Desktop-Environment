# deepin-gtk-theme packaging notes

Upstream: https://github.com/linuxdeepin/deepin-gtk-theme  
Source used by this spec: direct linuxdeepin upstream (25.3.7)  
Spec: `deepin-gtk-theme.spec`

## Patches

### `01-fsf-address.patch`
The CSS headers contain the old FSF postal address. The patch points them at
the current GPL URL so rpmlint no longer reports an outdated address. This is
a license-notice cleanup only.

### `02-headerbar-default-decoration.patch`
GTK 3 client-side decorations in the default (compact) header bar clipped the
title buttons and left an asymmetric gap on the right. The patch keeps the
button padding intact and zeroes the right margin only for
`headerbar.default-decoration`, matching Fedora's GTK 3 decoration metrics.

## Build notes

This is a data/theme package, not compiled code. The spec installs the GTK,
GNOME Shell and metacity themes.
