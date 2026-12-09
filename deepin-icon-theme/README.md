# deepin-icon-theme packaging notes

Upstream: https://github.com/linuxdeepin/deepin-icon-theme  
Source used by this spec: direct linuxdeepin upstream (2026.02.28)  
Spec: `deepin-icon-theme.spec` — packaged as `deepin-icon-theme 2026.02.28-1`

## Patches

### `01-hicolor-destdir.patch`
The `hicolor-links` target always writes to `./usr/share/icons/hicolor`,
which bypasses the packaging buildroot. The patch passes `DESTDIR` through so
the links are created below the requested root.

## Build notes

Data-only icon package. It installs `bloom`, `bloom-dark`, `bloom-classic`,
`bloom-classic-dark`, `vintage` and the shared `hicolor` links.

## Known issue: GTK 4 window buttons and menu icons come from bloom

GTK 4 does not use theme CSS images for window buttons. `gtk/gtkwindowcontrols.c`
creates plain `GtkImage`s with `use-fallback = TRUE` and these icon names:

```text
window-minimize-symbolic
window-maximize-symbolic / window-restore-symbolic
window-close-symbolic
```

`use-fallback = TRUE` goes through
`g_themed_icon_new_with_default_fallbacks()`, which expands the name by
stripping trailing dash components:

```text
window-maximize-symbolic -> window-maximize-symbolic, window-symbolic,
                            window-maximize, window
open-menu-symbolic       -> open-menu-symbolic, open-symbolic,
                            open-menu, open
```

bloom ships **no** `*-symbolic` window or menu icons, but it does ship the
plain variants:

```text
/usr/share/icons/bloom/actions/24/window-maximize.svg   (a "+" shape)
/usr/share/icons/bloom/actions/24/window-minimize.svg
/usr/share/icons/bloom/actions/22/window-close.svg
/usr/share/icons/bloom/actions/24/open-menu.svg
```

So the first candidate misses, and the plain Bloom icon wins over GNOME's
symbolic one.  The result is libadwaita layout with deepin glyphs.

The inheritance chain makes it worse: `bloom/index.theme` declares
`Inherits= Papirus`, but Fedora does not ship `papirus-icon-theme`, so there
is no fallback to `Adwaita` at all.  `bloom-classic-dark` and `vintage` also
list `Papirus`, and `Sea` inherits a `deepin` theme that does not exist here.

GTK 3 is unaffected: its title buttons are drawn from
`gtk-3.0/assets/titlebutton-*.png` in the theme CSS, not from the icon theme.

### Fix (`02-inherit-adwaita.patch`)

Only `bloom/index.theme` needs to change; the other themes inherit `bloom`
(`bloom-dark -> bloom`, `bloom-classic -> bloom`,
`bloom-classic-dark -> bloom-classic,bloom`, `vintage -> bloom`), so they pick
the fix up automatically — verified by resolving `window-maximize-symbolic`
through each theme. Put `Adwaita` **first**, keep `Papirus` after it for the
other icons:

```ini
# bloom/index.theme  (the only file the patch touches)
-Inherits= Papirus
+Inherits=Adwaita,Papirus,hicolor
```

Order matters. `gtkicontheme.c` inserts each `Inherits` entry recursively and
then `g_list_reverse()`es `self->themes` in `load_themes()`, so an entry
earlier in `Inherits` has higher priority.  `papirus-icon-theme` is actually
available in Fedora (just not installed here) and ships its own
`window-*-symbolic` and `open-menu-symbolic`, so `Papirus,Adwaita` would give
Papirus glyphs:

```text
Inherits=Adwaita,Papirus,hicolor
  Current icon themes: bloom Adwaita AdwaitaLegacy hicolor Papirus breeze
  window-maximize-symbolic -> Adwaita/symbolic/ui/window-maximize-symbolic.svg

Inherits=Papirus,Adwaita,hicolor
  Current icon themes: bloom Papirus breeze hicolor Adwaita AdwaitaLegacy
  window-maximize-symbolic -> Papirus/16x16/symbolic/actions/window-maximize-symbolic.svg
```

Because a theme's own icons still win, Bloom keeps every icon it actually
provides (`folder`, `text-x-generic`, plain `window-close`, ...) while the
missing `*-symbolic` window/menu icons resolve to Adwaita.  Verified with
`Gtk.IconTheme.lookup_by_gicon()` plus offscreen renders; GTK 3 renders
byte-identical before and after.

The spec adds `Requires: adwaita-icon-theme` (GTK 3/4 already require it, so
this adds no new dependency) and does **not** hard-require
`papirus-icon-theme`; it stays an optional fallback.

Packaged as `deepin-icon-theme 2026.02.28-2`.  Tracked in
`Fedora-DDE完美补全计划.md` section 7.
