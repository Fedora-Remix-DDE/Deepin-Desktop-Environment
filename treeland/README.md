# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `d8e57fe45f9fba040e069ae9514cc74dfb0e30a6` (`d8e57fe`),
packaged as `treeland 0.12.6-4.20261226gitd8e57fe`.

The fork is rebased onto [`linuxdeepin/treeland` master (`5cdc6ef05`)](https://github.com/linuxdeepin/treeland/commit/5cdc6ef05bd01ce3ba6c0bbf53986c964debb993). The update adopts upstream's force-render damage handling, three-argument output commit-job callbacks, output-group migration/invalidate ordering, XWayland `_NET_WM_ALLOWED_ACTIONS` support, the `user@.service.d/treeland.conf` drop-in and session-stop shutdown behavior; local commits are rewrapped on top. Upstream text-input focus lifecycle, persistent input popups, F_CursorRect-gated popup placement and IM candidate panel repositioning are adopted directly; the local input-method additions cover seat keyboard-filter routing, session isolation and socket recovery, and caret/window geometry tracking across outputs.

## Fork delta

0.12.6 使用上游的 Qt Quick 损伤树、按输出的帧调度、缓冲区历史及 DConfig 调试开关，
并适配 Qt 6.12 的私有 ABI 与 QRhi。Vulkan 和原生 GLES2 默认启用局部重绘；
设置 `WAYLIB_DAMAGE=off` 可回退到完整绘制。显式 Vulkan 后端与自动选后端的策略仍分属两个提交。

启动器独立缓存壁纸模糊，翻页时可复用；壁纸、尺寸或效果参数改变时刷新。窗口背景模糊
仅在采样内容和映射可确认不变时复用快照；背景损伤、未知渲染范围、重采样或输出恢复时重新抓取。
RPM 另行应用两个补丁：修正锁屏标志的备用资源地址；在登录和锁屏界面显示 os-release 中
Fedora 衍生版的名称与标志。

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan rendering for Qt Quick, selectable with `WLR_RENDERER=vulkan`;
- automatic renderer selection that prefers Vulkan, then hardware GLES2
  and finally Pixman, while honoring explicit overrides and skipping
  pre-1.3 NVIDIA devices on the automatic Vulkan path;
- Qt 6.12 scene graph and QRhi adaptations for upstream partial redraws,
  including nested layer rendering and texture retirement;
- backend-specific backdrop textures and synchronization, mirror source
  changes that preserve window ownership, and rollback of rejected layouts;
- X11 layer and transient ordering using upstream's stacking helpers,
  oversized popup bounds and classification of untyped transient menus;
- fractional DPI handling for Electron/Chromium via XSETTINGS
  `Gdk/UnscaledDPI`;
- input-method seat keyboard-filter routing, session isolation, IME socket
  reconnection and caret/window geometry tracking across outputs, on top of
  upstream text-input and input-popup lifecycle fixes;
- Show Desktop cancellation scoped to the windows it hid, with activation
  revalidation when modal dialogs or focus owners change;
- pointer-drag hover/release handling and drag-icon teardown tied to
  `wlr_drag_icon` rather than the client `wl_surface`;
- generic Vulkan DMA-BUF texture modifier max-extent filtering folded into
  `feat(vulkan): enhance the Vulkan backend`: query each advertised modifier
  with the exact dde-wlroots import parameters (external DMA-BUF memory,
  DRM format modifier, `SAMPLED|TRANSFER_SRC` usage and mutable-sRGB format
  list with non-mutable fallback), require `IMPORTABLE`, and drop only
  modifiers strictly dominated in width and height by another modifier of the
  same format; stale surface-buffer rejection after a failed import also
  avoids large-window corruption;
- wl_pointer implicit-grab preservation across Qt hover changes and
  enter-serial validation for cursor-shape/`set_cursor` requests;
- partial `ext-background-effect-v1` blur regions and cached Launchpad wallpaper effects;
- the cursor-provider sampling crash fix folded into
  `feat(vulkan): enhance the Vulkan backend`: `CursorTextureProvider`
  forwards `hasTexture()` to its proxy, stale proxies are cleared when
  switching back to image cursors, cursor provider cleanup handles a missing
  window, and `prepareTextureSampling()` validates and caches the effective
  `QSGTexture`/`QRhiTexture`/wlroots texture before use;
- audited Vulkan/QRhi and QML hardening in the QML/Vulkan commit: signaled frame-fence
  SYNC_FD export handling, retained capture targets through deferred Vulkan
  retirement, `n_ignore_locks` accounting for clientSamples, Qt/wlroots
  device/queue validation, exact enabled instance extensions, fail-closed
  software/GPU renderer conflicts and 10-bit copy mismatches, QPointer-context
  blitter callbacks, serialized-format damage-clear pipeline cache, plain-text
  rendering of client titles/appIds, bounded appId configuration caches, and
  the lock-screen DTK Vulkan workaround;
- the pointer implicit-grab fix and cursor enter-serial validation merged into
  one `fix(seat)` commit;
- skip sessions whose shutdown has started when fanning out XSettings scale
  updates, preventing a queued apply() from racing XWayland teardown and raising
  SIGPIPE during logout/relogin;
- client-triggered Wayland protocol lifetime hardening: non-owning
  `wl_resource` references are tracked with `WlResourceDestroyWatcher`,
  detached seat/surface objects become inert and are skipped by lookup,
  wallpaper surfaces carry a real wlroots role object, layer-shell extension
  objects die with their wl_surface, invalid capture masks fail with
  `source_failed(other)`, and bare text-input surfaces are ignored safely;
- explicit `qt6-qt5compat` runtime requirement for DTK QML effects;
- CRTC mode resynchronisation after VT switches.

## 补丁说明 / Patches

### Patch0: [`03-fix-logo-resource-url.patch`](03-fix-logo-resource-url.patch)

把 `DSysInfo::distributionOrgLogo()` 的备用地址从 `:/dsg/logo.svg` 改为
`qrc:/dsg/icons/logo.svg`。当发行版没有提供透明标志时，QML 能找到内置 SVG，
避免锁屏或登录界面出现空白标志。

The lock screen now passes `qrc:/dsg/icons/logo.svg` instead of
`:/dsg/logo.svg` as the fallback to `DSysInfo::distributionOrgLogo()`.
If no transparent distribution logo is available, QML can load the
embedded SVG rather than leaving the greeter logo blank.

## Build notes

The bundled Waylib requires Qt 6.12 or newer, including the Qt Quick and Qt GUI
private development packages. Treeland also builds against `dde-wlroots-devel >=
0.20.2-16` and the DTK declarative/system settings modules. The spec uses
`pkgconfig(udev)` to locate the backlight helper and rules directory. DDM starts
Treeland for the greeter and the user session.
