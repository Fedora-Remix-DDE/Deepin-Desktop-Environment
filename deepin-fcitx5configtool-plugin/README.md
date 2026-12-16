# deepin-fcitx5configtool-plugin packaging notes

Upstream: https://github.com/linuxdeepin/deepin-fcitx5configtool-plugin  
Source used by this spec: direct linuxdeepin upstream (6.1.0)  
Spec: `deepin-fcitx5configtool-plugin.spec`

## Patches

### `01-fedora-cxx20.patch`
Fedora's fcitx5 5.1.23 headers require C++20 and
`fcitx-utils/stringutils.h`. Upstream pins `CMAKE_CXX_STANDARD 17` in the
plugin and helper subdirectories and does not add the Fcitx5 Utils include
path. The patch raises the standard to 20 and adds the include/forced include
at the `src/` level. The restructured 6.1.0 helper inherits both settings
from `src/CMakeLists.txt`, so it needs no separate hunk. This is a Fedora
build adaptation.

## Build notes

The plugin is a DCC v1.1 QML page.  The 6.1.0 rewrite installs the helper
translation catalogs under
`/usr/share/dcc-fcitx5configtool-exec/translations` instead of gettext
`.mo` files, removes the old `kbd-layout-viewer6` application, and reads the
XKB layout descriptions from `/usr/share/X11/xkb/rules`.  The spec requires
`fcitx5-qt-qt6gui` for the GUI wrapper, `qt6-qtdeclarative` for the QML
modules and `xkeyboard-config` for that data. It depends on
`dde-control-center-devel` at build time.
