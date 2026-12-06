# gsettings-qt packaging notes

Upstream: https://gitlab.com/ubports/development/core/gsettings-qt  
Source used by this spec: direct UBports upstream (1.1.1), not linuxdeepin  
Spec: `gsettings-qt6.spec`

## Patches

### `01-optional-qml-plugin.patch`
The `QmlPlugins` CMake module and `qmlplugindump` are Ubuntu/Debian packaging
helpers. DDE only needs the C++ GSettings library, so the patch returns early
from the optional QML plugin subdirectory instead of failing on Fedora's
missing packaging helpers.

## Build notes

This is the Qt 6/GIO settings bridge used by `dde-appearance` and other
components that read GSettings.
