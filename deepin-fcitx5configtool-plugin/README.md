# deepin-fcitx5configtool-plugin packaging notes

Upstream: https://github.com/linuxdeepin/deepin-fcitx5configtool-plugin  
Source used by this spec: direct linuxdeepin upstream (6.0.43)  
Spec: `deepin-fcitx5configtool-plugin.spec`

## Patches

### `01-fedora-cxx20.patch`
Fedora's fcitx5 5.1.23 headers require C++20 and
`fcitx-utils/stringutils.h`. Upstream pins `CMAKE_CXX_STANDARD 17` in several
subdirectories and does not add the Fcitx5 Utils include path. The patch
raises the standard to 20 and adds the include/forced include at the `src/`
level. This is a Fedora build adaptation.

## Build notes

The plugin is a control-center page; it depends on `dde-control-center-devel`.
