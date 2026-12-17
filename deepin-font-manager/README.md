# deepin-font-manager packaging notes

Upstream: https://github.com/linuxdeepin/deepin-font-manager  
Source used by this spec: direct linuxdeepin upstream (6.5.45)  
Spec: `deepin-font-manager.spec`

## 补丁说明 / Patches

### Patch0: [`01-qt6-moc-iid.patch`](01-qt6-moc-iid.patch)

当前补丁只修正字体预览插件的安装路径：用 `CMAKE_INSTALL_LIBDIR` 代替 Debian 多架构目录，
让文件管理器能在 `/usr/lib64/dde-file-manager/plugins/previews` 找到插件。
文件名沿用早期的 moc 修复；上游已在 `main.cpp` 定义 IID，相关代码改动已移除。

The remaining hunk uses `CMAKE_INSTALL_LIBDIR` instead of the Debian
multiarch layout so DFM can find the font preview plugin under
`/usr/lib64/dde-file-manager/plugins/previews`. The filename refers to an
older Qt 6 moc fix. Upstream now defines the IIDs in `main.cpp`, so the
patch no longer edits that file.

## Build notes

The package ships the font manager application and a DFM preview plugin
built against `dde-file-manager-devel`.
