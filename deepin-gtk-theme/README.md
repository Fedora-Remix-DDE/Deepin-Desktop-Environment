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

### `03-maximized-restore-button.patch`
GTK 3 keeps `.titlebutton.maximize` when the window is maximized. The theme
hides GTK's symbolic icon, so the patch uses the window's `.maximized` class
to select the existing restore images for normal, backdrop, hover and pressed
states in all four GTK 3 stylesheets.

## Build notes

This is a data/theme package, not compiled code. The spec installs the GTK,
GNOME Shell and metacity themes.

## GTK 4 coverage (intentionally none)

Upstream ships **no `gtk-4.0` directory**; the package installs only
`gtk-2.0` and `gtk-3.0` CSS under `/usr/share/themes/deepin{,-dark}`.

This is deliberate for this Remix: GTK 4 output should stay stock
(GTK's built-in `Default` stylesheet for plain GTK 4, libadwaita's own
stylesheet for `Adw.*` applications).  Only GTK 3 should follow the deepin
look.

Two consequences worth knowing:

- `gtk-theme-name=deepin` has no effect on GTK 4.  So does setting it to
  `Adwaita` or `Default`: none of those names has a `gtk-4.0` directory, so
  GTK 4 lands on the same built-in sheet either way.
- Do **not** "fix" this by generating a `gtk-4.0/gtk.css` from the libadwaita
  gresource unless the goal changes to theming GTK 4.  A plain GTK 4 process
  cannot `@import` a libadwaita resource (the CSS must be vendored), and GTK
  4.24.2 does not evaluate `@media (prefers-color-scheme: dark)` inside a
  theme stylesheet, so the dark variant would have to be unwrapped into a
  `gtk-dark.css` selected by `color-scheme=prefer-dark`.

The real issue behind "GTK 4 window buttons look wrong" is the icon theme,
not this theme package: see `deepin-icon-theme/README.md`.
