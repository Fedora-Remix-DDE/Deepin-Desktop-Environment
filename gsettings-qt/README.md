# gsettings-qt packaging notes

Upstream: https://gitlab.com/ubports/development/core/gsettings-qt  
Source used by this spec: direct UBports upstream (1.1.1), not linuxdeepin  
Spec: `gsettings-qt6.spec`

## 补丁说明 / Patches

### Patch0: [`01-optional-qml-plugin.patch`](01-optional-qml-plugin.patch)

在 `GSettings/CMakeLists.txt` 开头直接 `return()`，跳过可选 QML 插件。
Fedora 无需提供 `QmlPlugins` 和 `qmlplugindump`，仍可构建 `dde-appearance`
等组件使用的 Qt 6 C++ GSettings 库。

The `QmlPlugins` CMake module and `qmlplugindump` are Ubuntu/Debian packaging
helpers. DDE only needs the C++ GSettings library, so the patch returns early
from the optional QML plugin subdirectory instead of failing on Fedora's
missing packaging helpers.

## Build notes

This is the Qt 6/GIO settings bridge used by `dde-appearance` and other
components that read GSettings.
