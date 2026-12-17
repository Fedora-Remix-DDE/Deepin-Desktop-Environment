# deepin-fcitx5configtool-plugin packaging notes

Upstream: https://github.com/linuxdeepin/deepin-fcitx5configtool-plugin  
Source used by this spec: direct linuxdeepin upstream (6.1.0)  
Spec: `deepin-fcitx5configtool-plugin.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-cxx20.patch`](01-fedora-cxx20.patch)

Fedora 的 Fcitx5 头文件需要 C++20。补丁把 `src/`、控制中心插件和 `fcitx5helper`
三个 CMake 文件中的 C++17 都改为 C++20，在 `src/` 统一添加 Fcitx5 Utils 头文件目录，
并强制包含 `fcitx-utils/stringutils.h`。将 `-g -Wall` 追加到已有编译参数，
避免覆盖 Fedora 的优化和加固选项。

Fedora's Fcitx5 headers require C++20. The patch replaces the C++17
settings in `src/`, `dcc-fcitx5configtool` and `fcitx5helper`, adds the
Fcitx5 Utils include path at the `src/` level and pre-includes
`fcitx-utils/stringutils.h`. Appending `-g -Wall` instead of replacing
`CMAKE_CXX_FLAGS` preserves Fedora's optimization and hardening flags.

## Build notes

The plugin is a DCC v1.1 QML page.  The 6.1.0 rewrite installs the helper
translation catalogs under
`/usr/share/dcc-fcitx5configtool-exec/translations` instead of gettext
`.mo` files, removes the old `kbd-layout-viewer6` application, and reads the
XKB layout descriptions from `/usr/share/X11/xkb/rules`.  The spec requires
`fcitx5-qt-qt6gui` for the GUI wrapper, `qt6-qtdeclarative` for the QML
modules and `xkeyboard-config` for that data. It depends on
`dde-control-center-devel` at build time.
