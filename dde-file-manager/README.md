# dde-file-manager packaging notes

Upstream: https://github.com/linuxdeepin/dde-file-manager
Source used by this spec: `Fedora-Remix-DDE/dde-file-manager` branch
`perf-enhanced`, commit `1d7e1979` (based on fork `master` `3b4d9ab`);
**Version stays `6.7.0` (Release 10)** because this pins bug/perf fixes on the
6.7.0 source rather than a new upstream release.
Spec: `dde-file-manager.spec`

## 设备快照缓存与事件增量更新（6.7.0-10，`1d7e1979`）

在多分区设备（例如主线内核平板有 140+ 分区）打开文件管理器时，原实现会在
`DeviceProxyManager::queryBlockInfo()` 中逐设备同步 `waitForFinished()` 调用
`QueryBlockDeviceInfo`，而 `BlockEntryFileEntity` 每次构造都强制
`reload=true`；侧边栏插入排序又在每次比较中新建两个 `EntryFileInfo`
（O(N²) 次同步 reload），`disksHiddenByDConf()`、`initMounts()`、
`hiddenPartitions()` 和标签页标题逻辑也会重复做 O(N) 全量查询。

`perf-enhanced` 分支（`1d7e1979`）的实现：

- daemon D-Bus 接口新增 `GetBlockDevicesInfo(int opts)` 与
  `GetProtocolDevicesInfo()`，一次返回 `DeviceWatcher` 已有缓存，旧接口
  保持不变以兼容旧客户端；
- `DeviceProxyManager` 维护线程安全的本地快照，启动时只拉取一次批量快照，
  本地过滤查询选项，并通过现有 `BlockDevicePropertyChanged`/挂载/容量/增删/
  文件系统/加锁信号增量更新；旧版 daemon 不支持批量接口时自动回退到旧
  逐设备接口；
- `BlockEntryFileEntity` 读取缓存信息不再强制 `reload=true`；
  `disksHiddenByDConf()` 在 DConf 隐藏列表为空时直接短路；
  `ComputerItemWatcher` 在异步查询前预加载快照、合并重叠查询并防止过期的
  `QFutureWatcher` 通知覆盖新结果；
- `makeSidebarItem()`/`updateSidebarItem()` 预计算设备排序键，
  `ComputerUtils::sortItem(QUrl, QUrl)` 直接比较缓存键，侧边栏排序比较器
  不再创建 `EntryFileInfo` 或产生 D-Bus I/O；
- 新增 daemon 批量接口、缓存过滤与信号更新、块设备实体不强制 reload、排序键
  缓存及侧边栏排序键写入等单测。本地/COPR 构建时仍叠加本 spec 的 Patch0–Patch5。

The fork branch `perf-enhanced` (`1d7e1979`, based on fork master `3b4d9ab`)
keeps Version 6.7.0 with Release 10. It adds daemon bulk snapshot methods
`GetBlockDevicesInfo`/`GetProtocolDevicesInfo`, keeps a thread-safe local device
snapshot in `DeviceProxyManager` updated by existing D-Bus signals (with a
transparent legacy-daemon fallback), stops `BlockEntryFileEntity` from forcing
`reload=true`, coalesces Computer watcher queries, short-circuits empty hidden
lists, and caches sidebar device sort keys so the comparator performs no
`EntryFileInfo` construction or D-Bus I/O. Patch0–Patch5 from this spec remain
applied on top of the fork source.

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

### Patch5: [`05-valid-devicepolicy-dropin.patch`](05-valid-devicepolicy-dropin.patch)

`src/services/deepin-service-group@.service.d/dde-file-manage-service-override.conf`
中的 `DevicePolicy=` 为空。`DevicePolicy` 是枚举型 systemd 配置，只接受
`auto`、`closed`、`strict`，空值不是合法的重置操作；systemd 会记录
`Failed to parse DevicePolicy=, ignoring: Invalid argument` 后忽略该行，实际
效果等同于不写这项配置。补丁直接删除这一行，消除解析错误，同时不覆盖其他
drop-in 或全局加固配置里设置的 `DevicePolicy`。该文件位于模板级
`deepin-service-group@.service.d/`，会作用于所有实例，因此不在这里强制写
`DevicePolicy=auto`；没有其他配置设置该项时，systemd 默认值就是 `auto`。

This fix was merged upstream in
[linuxdeepin/dde-file-manager#4958](https://github.com/linuxdeepin/dde-file-manager/pull/4958)
after the 6.7.0 tag was cut (`a9bad777`, 2026-12-28), so 6.7.0 still needs
this patch; drop it when the next upstream tag includes the merge.

The file-manager service drop-in set `DevicePolicy=` to an empty value.
`DevicePolicy` is an enum (`auto`, `closed`, or `strict`), and an empty
value is not a valid reset: systemd logs
`Failed to parse DevicePolicy=, ignoring: Invalid argument` and ignores the
line, so its effective behavior was the same as omitting the setting. The
patch removes the line to eliminate the parse error without overriding
`DevicePolicy` settings from other drop-ins or system-wide hardening. Since
this file lives in the template-wide `deepin-service-group@.service.d/`
directory and applies to every instance, it should not force
`DevicePolicy=auto`; systemd already defaults to `auto` when no other
configuration sets it.

### 已并入上游 / Merged upstream in 6.7.0

- `05-map-renamed-efi-icons.patch` 对应上游 `b0bdfa573 fix: map renamed EFI image MIME icons to legacy theme icons`，已在 6.7.0 中，补丁删除。
- `06-accept-run-media-unmount-owner.patch` 对应上游 `16f604a77 fix: bypass polkit when unmounting own /run/media mount`，已在 6.7.0 中，补丁删除。

The former Patch5 (`05-map-renamed-efi-icons.patch`) and Patch6
(`06-accept-run-media-unmount-owner.patch`) were merged upstream in 6.7.0
as `b0bdfa573` and `16f604a77` and were removed from this package.

## Build notes

Upstream 6.7.0's smart-directory plugin requires util-dfm 1.4.7 or newer
for the new dfm-search `SearchEntryKind`/`setEntryKind`, `setSearchScope`
and `setTimeRangeFilters` APIs. The spec requires `util-dfm-devel >= 1.4.7`
at build time and `util-dfm-search >= 1.4.7` at runtime.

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
