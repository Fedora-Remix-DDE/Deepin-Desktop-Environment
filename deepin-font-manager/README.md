# deepin-font-manager packaging notes

Upstream: https://github.com/linuxdeepin/deepin-font-manager  
Source used by this spec: direct linuxdeepin upstream (6.5.45)  
Spec: `deepin-font-manager.spec`

## Patches

### `01-qt6-moc-iid.patch`
The preview plugin install path hard-codes `lib/`, so the plugin lands in
`/usr/lib` instead of Fedora's `/usr/lib64`. The patch uses
`CMAKE_INSTALL_LIBDIR`. The original Qt 6 moc IID hunk is no longer needed:
upstream now defines the IIDs in `main.cpp`, and only the install-path hunk
remains.

## Build notes

The font manager is a control-center plugin and depends on
`dde-file-manager-devel` for the preview plugin.
