# dtkdeclarative packaging notes

Upstream: https://github.com/linuxdeepin/dtkdeclarative  
Source used by this spec: direct linuxdeepin upstream (6.7.58)  
Spec: `dtk6declarative.spec`

## 补丁说明 / Patches

### Patch0: [`01-qt611-palette.patch`](01-qt611-palette.patch)

把 `DTK.makeIconPalette()` 的声明和实现都改为接收 `QQuickPalette *`，与 QML
属性的实际类型一致。这样 Qt 6.11 的 QML 引擎不再尝试为 `const QQuickPalette *`
生成元对象，避免调用图标调色板接口时崩溃。

Qt 6.11's QML engine cannot build a meta object for `const QQuickPalette *`
when QML calls `DTK.makeIconPalette()`; it aborts in
`QtPrivate::MetaObjectForType<const QQuickPalette *>`. The QML property already
exposes a non-const pointer, so the patch takes `QQuickPalette *` in the
invokable as well.

## Build notes

This is a DTK QML module used by dde-shell, dde-launchpad and other QML
components. The patch is a Qt 6.11 compatibility fix.

dtkdeclarative 6.7.58 is built against the released dtkcore/dtkgui 6.7.58
tags, so the spec keeps the usual `>= %{version}` build floor.  6.7.58 makes
`HighlightPanel` derive from `T.Control` and uses the host window palette for
`Popup`/`ToolTip`; the Qt 6.11 palette patch still applies unchanged.
