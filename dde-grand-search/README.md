# dde-grand-search packaging notes

Upstream: https://github.com/linuxdeepin/dde-grand-search  
Source used by this spec: direct linuxdeepin upstream (6.1.5)  
Spec: `dde-grand-search.spec`

## Patches

### `01-fedora-libdir.patch`
Upstream computes the plugin directory as
`${CMAKE_INSTALL_PREFIX}/lib/${CMAKE_LIBRARY_ARCHITECTURE}`, which is a
Debian multiarch layout. The patch uses `CMAKE_INSTALL_LIBDIR` so the searcher
plugins land in Fedora's `/usr/lib64` on both x86_64 and aarch64.

### `02-readme-content.patch`
The source ships an empty `.readme` in the external searcher plugin
directory. Filling it explains that the directory is for third-party searchers
and prevents tools from treating an empty file as an error. This is a
documentation-only patch.

## Build notes

The daemon needs `util-dfm-devel`, `dde-shell-devel`, `dde-tray-loader-devel`,
`deepin-service-manager-devel`, `deepin-pdfium-devel`, Boost and lucene++.
