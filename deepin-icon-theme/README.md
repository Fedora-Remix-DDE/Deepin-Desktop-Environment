# deepin-icon-theme packaging notes

Upstream: https://github.com/linuxdeepin/deepin-icon-theme  
Source used by this spec: direct linuxdeepin upstream (2026.02.28)  
Spec: `deepin-icon-theme.spec`

## Patches

### `01-hicolor-destdir.patch`
The `hicolor-links` Makefile target always writes to
`./usr/share/icons/hicolor`, bypassing RPM's buildroot. The patch passes
`DESTDIR` to `tools/hicolor.links` so the links are created below
`%{buildroot}` and packaged normally. Without it the links are left in the
source tree and the RPM is incomplete.

## Build notes

This is a noarch data package; the patch affects only the build/install step.
