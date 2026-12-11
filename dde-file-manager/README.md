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

### `03-install-scripts-as-programs.patch`
Upstream installs `dfm-trash.sh` and `dde-property-dialog` with
`install(FILES ... DESTINATION bin)`, which gives them mode `0644`.
`dfm-trash.sh` backs the desktop Trash icon, so the DDE application launcher
starts a systemd transient unit whose `ExecStart` cannot execute the
non-executable script and fails with `203/EXEC`.  The Trash icon therefore
does nothing before `dfm-trash.sh` can call `xdg-open trash:///`.  The patch
switches both scripts to `install(PROGRAMS ...)`, which installs them `0755`.
The spec also pins `%attr(0755,root,root)` on both files so a future upstream
regression cannot silently bring back the broken mode.

## Build notes

The spec builds the framework, libraries, services plugins and desktop
package. The AppImage thumbnail feature is intentionally disabled, not the
AppImage MIME type itself.

## Runtime GVfs backends

Fedora splits the GVfs device backends into subpackages.  DFM's protocol
device monitor and network mounter need them at runtime, so the spec requires:

- `gvfs-mtp` for Android MTP;
- `gvfs-gphoto2` for PTP cameras and Android PTP mode;
- `gvfs-afc` for iPhone/iPad AFC;
- `gvfs-smb` for SMB root browsing and the GVfs fallback mount path;
- `gvfs-nfs` for NFS.

The base `gvfs` package already provides FTP/SFTP/DAV/HTTP/CDDA/network/DNSSD.
`gvfs-goa` is intentionally not required: DDE does not integrate GNOME
Online Accounts.

