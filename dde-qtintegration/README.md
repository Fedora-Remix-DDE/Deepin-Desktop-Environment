# deepin-qt6integration packaging notes

Upstream: https://github.com/linuxdeepin/dde-qtintegration  
Source used by this spec: direct linuxdeepin upstream (6.7.56)  
Spec: `deepin-qt6integration.spec`

## Patches

### `01-fix-null-toolbutton.patch`
QQC2's `KQuickStyleItem` renders QML ToolButtons without a `QWidget`.
`ChameleonStyle::drawControl()` nevertheless dereferenced `w` when reading
the `_d_calendarToolBtn` property, which crashes Discover's update page and
other Qt Quick Controls applications. The patch guards the property read with
`w &&`. QStyle explicitly allows a null widget here, so the style must handle
it.

## Build notes

The package provides the Chameleon widget style, the Deepin platform theme,
icon engines and image format plugins. DTK 5 is disabled.
