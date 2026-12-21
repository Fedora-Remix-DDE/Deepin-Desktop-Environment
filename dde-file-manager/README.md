# dde-file-manager packaging notes

Upstream: https://github.com/linuxdeepin/dde-file-manager  
Source used by this spec: direct linuxdeepin upstream (6.6.15)  
Spec: `dde-file-manager.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-disable-appimage-qt611.patch`](01-fedora-disable-appimage-qt611.patch)

Fedora 不提供 `libappimage`。补丁移除 CMake 查找和链接要求，定义 `DFM_DISABLE_APPIMAGE`，
让 AppImage 缩略图生成器返回空图，保留 MIME 类型识别。文件名中的 `qt611` 沿用旧名，
当前补丁没有修改 `QString::arg()`。

Fedora does not ship `libappimage`. The patch removes the CMake lookup
and link dependency and defines `DFM_DISABLE_APPIMAGE`. The thumbnail
creator returns an empty image, while AppImage MIME handling remains
available. Despite the historical `qt611` suffix, the current patch has
no `QString::arg()` change.

### Patch1: [`02-pc-remove-libappimage.patch`](02-pc-remove-libappimage.patch)

配合 Patch0，从 `dfm6-base.pc` 的 `Requires.private` 中去掉 `libappimage`，
避免下游使用 pkg-config 时仍被要求安装已禁用的库。

The installed `dfm6-base.pc` must not advertise a private dependency that
Fedora does not provide. Removing `libappimage` from `Requires.private` keeps
downstream pkg-config users buildable.

### Patch2: [`0001-dpf-centralize-event-converter.patch`](0001-dpf-centralize-event-converter.patch)

把 `EventConverter::convertFunc` 从头文件中的内联静态变量改为框架内的唯一定义。
宿主和动态加载的插件共用同一份转换回调，避免插件注册的回调在另一模块中不可见。

The framework now defines `EventConverter::convertFunc` once in `event.cpp`
instead of defining it inline in a header. The host and dynamically loaded
plugins share the callback, so registration in one module is visible to
the others.

### Patch3: [`03-install-scripts-as-programs.patch`](03-install-scripts-as-programs.patch)

用 CMake 的 `install(PROGRAMS ...)` 安装 `dfm-trash.sh` 和 `dde-property-dialog`，
将权限从 `0644` 改为 `0755`。这样桌面回收站和属性对话框可以正常启动，避免 systemd
因脚本不可执行而报 `203/EXEC`。spec 也用 `%attr` 固定了权限。

`install(PROGRAMS ...)` gives `dfm-trash.sh` and `dde-property-dialog`
mode `0755` instead of `0644`. This lets the property dialog launch and
the desktop Trash icon reach `xdg-open trash:///` instead of failing with
systemd's `203/EXEC`. The spec also pins `%attr(0755,root,root)` on both.

### Patch4: [`04-wayland-non-grabbing-completer-popup.patch`](04-wayland-non-grabbing-completer-popup.patch)

Wayland 下，地址栏的补全弹窗反复抢占键盘焦点，可能丢失按键释放事件，导致末尾字符连续重复。
补丁在 `QCompleter::setPopup()` 之后将补全列表改为 `Qt::ToolTip | Qt::WindowDoesNotAcceptFocus`，
设置 `WA_ShowWithoutActivating` 并跳过主动聚焦和激活。焦点留在地址栏，
输入法首次输入时也不依赖 `lastInputDevice()`。修复只在 DFM 的 Wayland 路径生效，X11 沿用原逻辑。

On Wayland, repeatedly grabbing focus for completions could lose a key
release and make the last character repeat. After `QCompleter::setPopup()`,
DFM changes the list to `Qt::ToolTip | Qt::WindowDoesNotAcceptFocus`,
sets `WA_ShowWithoutActivating` and skips explicit focus and activation.
The address bar keeps keyboard focus even when IME input arrives before
`lastInputDevice()` is available. The fix is local to DFM's Wayland path;
X11 keeps its original popup behavior.

### Patch5: [`05-map-renamed-efi-icons.patch`](05-map-renamed-efi-icons.patch)

shared-mime-info 将磁盘镜像和 CD 镜像的规范 MIME 类型改名为
`application/vnd.efi.img` / `application/vnd.efi.iso`，旧名仅保留为 alias；而
`deepin-icon-theme` 仍以旧名 `application-x-raw-disk-image` /
`application-x-cd-image` 提供图标。Qt 给出的 `iconName()` 是新名，直接查主题失败：`.img` 因为没有
`<generic-icon>` 会回退到 `application-x-generic` 白色通用文件图标，`.iso`
只能依赖 `media-optical` 通用设备图标。补丁在 DDE 的旧 MIME 图标兼容映射中
把这两个新名映射回主题里的旧图标名，并在 `LocalFileIconProvider` 的兼容表中
同步，恢复 deepin-icon-theme 为磁盘镜像/CD 镜像准备的专用图标。

shared-mime-info renamed the canonical raw-disk and CD image MIME types to
`application/vnd.efi.img` / `application/vnd.efi.iso` and kept the old names
only as aliases, while `deepin-icon-theme` still ships
`application-x-raw-disk-image` / `application-x-cd-image`. Qt's `iconName()`
returns the new name and theme lookup fails: `.img` falls back to
`application-x-generic` (a generic white file), while `.iso` only gets the
generic `media-optical` device icon. The patch maps the renamed MIME icon
names back to the legacy theme names in DDE's compatibility map and mirrors
the mapping in `LocalFileIconProvider`, restoring the dedicated disk/CD image
icons from deepin-icon-theme.

### Patch6: [`06-accept-run-media-unmount-owner.patch`](06-accept-run-media-unmount-owner.patch)

`CommonMountHelper::checkAuthentication()` 的卸载免 polkit 分支只识别
`/media/<user>/...`，但 Fedora 的 udisks2 默认把可移动介质挂载在
`/run/media/<user>/...`。因此每次卸载/弹出 U 盘，DDE 都会先调用系统
`MountControl.Unmount` 并因为路径不匹配而请求
`org.deepin.Filemanager.MountController` 认证。补丁把匹配规则扩展到
`/media` 和 `/run/media`，同时保留 canonical path 校验和挂载点 owner 的 UID
比较；其他用户仍走 polkit。测试覆盖 `/media`、`/run/media` 本人绕过、
其他用户走 polkit 以及非 canonical 路径拒绝。

The polkit bypass for unmounting the caller's own mount in
`CommonMountHelper::checkAuthentication()` only recognized
`/media/<user>/...`, while Fedora's udisks2 mounts removable media under
`/run/media/<user>/...`. Every DDE unmount/eject therefore called the
system `MountControl.Unmount` first and requested
`org.deepin.Filemanager.MountController` authorization because the path did
not match. The patch accepts both `/media` and `/run/media` while keeping the
canonical-path check and the mount-point owner UID comparison; other users
still go through polkit. Tests cover own `/media` and `/run/media` paths,
another user falling back to polkit, and non-canonical paths being rejected.

## Build notes

The spec builds the framework, libraries, service plugins and desktop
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
