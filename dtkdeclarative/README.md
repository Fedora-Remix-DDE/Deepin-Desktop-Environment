# dtkdeclarative packaging notes

Upstream: https://github.com/linuxdeepin/dtkdeclarative  
Source used by this spec: direct linuxdeepin upstream (6.7.56)  
Spec: `dtk6declarative.spec`

## Patches

### `01-qt611-palette.patch`
Qt 6.11's QML engine cannot build a meta object for `const QQuickPalette *`
when QML calls `DTK.makeIconPalette()`; it aborts in
`QtPrivate::MetaObjectForType<const QQuickPalette *>`. The QML property already
exposes a non-const pointer, so the patch takes `QQuickPalette *` in the
invokable as well.

## Build notes

This is a DTK QML module used by dde-shell, dde-launchpad and other QML
components. The patch is a Qt 6.11 compatibility fix.

dtkdeclarative 6.7.56 is built against the 6.7.56 dtkcore/dtkgui release
commits (see the top-level README: those modules have no 6.7.56 tag yet), so
the spec keeps the usual `>= %{version}` build floor.
