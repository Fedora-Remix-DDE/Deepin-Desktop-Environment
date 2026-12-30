# dde-grand-search packaging notes

Upstream: https://github.com/linuxdeepin/dde-grand-search  
Source used by this spec: direct linuxdeepin upstream (6.2.0)  
Spec: `dde-grand-search.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-libdir.patch`](01-fedora-libdir.patch)

将搜索插件目录从 Debian 的 `lib/${CMAKE_LIBRARY_ARCHITECTURE}` 改为
`CMAKE_INSTALL_LIBDIR`，使 x86_64 和 aarch64 上的插件都安装到 Fedora 的
`/usr/lib64` 下，避免安装位置与 RPM 文件清单不符。

Upstream computes the plugin directory as
`${CMAKE_INSTALL_PREFIX}/lib/${CMAKE_LIBRARY_ARCHITECTURE}`, which is a
Debian multiarch layout. The patch uses `CMAKE_INSTALL_LIBDIR` so the searcher
plugins land in Fedora's `/usr/lib64` on both x86_64 and aarch64.

### Patch1: [`02-readme-content.patch`](02-readme-content.patch)

给外部搜索插件目录中原本为空的 `.readme` 补上用途说明，方便第三方插件开发者识别目录，
同时避免打包检查报告空文件。

The source ships an empty `.readme` in the external searcher plugin
directory. Filling it explains that the directory is for third-party searchers
and prevents tools from treating an empty file as an error. This is a
documentation-only patch.

## Build notes

The daemon needs `util-dfm-devel`, `dde-shell-devel`, `dde-tray-loader-devel`,
`deepin-service-manager-devel`, `deepin-pdfium-devel`, Boost and lucene++.

6.2.0 adds App Store application search and migrates search settings to
DConfig, installing `org.deepin.dde.grand-search.json` under
`%{_datadir}/dsg/configs/org.deepin.dde.grand-search/`; the spec packages it.
