# deepin-desktop-schemas packaging notes

Upstream: https://github.com/linuxdeepin/deepin-desktop-schemas  
Source used by this spec: direct linuxdeepin upstream (6.0.13)  
Spec: `deepin-desktop-schemas.spec`

## Patches

### `0001-fix-duplicate-mediakey-metadata.patch`
The `away` key contains a second empty `<summary/>` and `<description/>`.
GLib's strict schema compiler rejects duplicate metadata, so the package cannot
run `glib-compile-schemas --strict`. The patch removes the duplicate empty
elements and keeps the real text and `XF86Away` default.

## Build notes

The spec runs `glib-compile-schemas --strict` in `%check`; this patch is what
makes the upstream schema pass it on Fedora.
