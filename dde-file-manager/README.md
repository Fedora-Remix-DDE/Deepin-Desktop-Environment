# dde-file-manager packaging notes

Upstream: https://github.com/linuxdeepin/dde-file-manager  
Source used by this spec: direct linuxdeepin upstream (6.6.13)  
Spec: `dde-file-manager.spec`

## Patches

### `0001-dpf-centralize-event-converter.patch`
The event framework originally declared `EventConverter::convertFunc` as an
inline static member. Dynamically loaded DFM plugins can then get different
copies of the callback and events are delivered to the wrong converter. The
patch gives the framework one out-of-line definition so every plugin and the
host share the same callback.

### `01-fedora-disable-appimage-qt611.patch`
Fedora does not ship `libappimage`. The patch uses the upstream
`DFM_DISABLE_APPIMAGE` path: AppImage files keep their MIME handling but the
thumbnail creator returns an empty image instead of linking libappimage. It
also passes an explicit `uint` to `QString::arg` for Qt 6.11.

### `02-pc-remove-libappimage.patch`
The installed `dfm6-base.pc` must not advertise a private dependency that
Fedora does not provide. Removing `libappimage` from `Requires.private` keeps
downstream pkg-config users buildable.

## Build notes

The spec builds the framework, libraries, services plugins and desktop
package. The AppImage thumbnail feature is intentionally disabled, not the
AppImage MIME type itself.
