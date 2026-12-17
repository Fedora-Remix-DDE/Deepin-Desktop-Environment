# deepin-qt6integration packaging notes

Upstream: https://github.com/linuxdeepin/dde-qtintegration  
Source used by this spec: direct linuxdeepin upstream (6.7.57)  
Spec: `deepin-qt6integration.spec`

## 补丁说明 / Patches

### Patch0: [`01-fix-null-toolbutton.patch`](01-fix-null-toolbutton.patch)

Qt Quick Controls 绘制工具按钮时可以不传 `QWidget`。补丁让 Chameleon 样式先检查
`w` 再读取 `_d_calendarToolBtn` 属性，避免 Discover 更新页等 QML 界面因空指针崩溃。

QQC2's `KQuickStyleItem` renders QML ToolButtons without a `QWidget`.
`ChameleonStyle::drawControl()` nevertheless dereferenced `w` when reading
the `_d_calendarToolBtn` property, which crashes Discover's update page and
other Qt Quick Controls applications. The patch guards the property read with
`w &&`. QStyle explicitly allows a null widget here, so the style must handle
it.

## Build notes

The package provides the Chameleon widget style, the Deepin platform theme,
icon engines and image format plugins. DTK 5 is disabled.
