# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `a780e07a60490ec8e5f5e8ab8d43279c52e14030` (`a780e07`),
packaged as `treeland 0.13.0-11.20270102gita780e07.clang`.

The fork is rebased onto [`linuxdeepin/treeland` master (`0fcab324b`)](https://github.com/linuxdeepin/treeland/commit/0fcab324b1f83d2d74f1ae66fdd6c132efedc49d) at version 0.13.0, following the earlier `7a4636f37` update that adopted the WaylandServer refactor. The latest upstream cursor update splits output and cursor buffer rendering across `WSwapchainBufferRenderer` and `WCursorBufferRenderer`, keeps the wlroots cursor swapchain and `cursor_front_buffer` synchronized for capture, always enables the cursor layer and tracks software-cursor locks, and exposes the final composited frame through `WOutputViewport` so mirrored outputs include software cursors through `WSGTextureProxyProvider`. The local commits are rewrapped on top; the local QML output object metatype fix remains dropped because upstream provides the same patch and test via [`linuxdeepin/treeland#1925`](https://github.com/linuxdeepin/treeland/pull/1925) (`ff3681ae`). The fork retains its local Vulkan renderer and render-buffer validation, automatic renderer selection, multi-output transactions and recovery, XWayland stacking, input-method routing/state, input-popup geometry, Show Desktop protection, QML damage/backdrop caching, and the session/lock-screen output-content invalidation and XWayland-disabled guards adapted to the moved WaylandServer interfaces. Absolute input devices are bound to their output so wlroots applies the output transform: touch and backend-tied absolute pointers follow output rotation, primary-output changes, seat reattachment and output removal, while relative pointers remain in layout coordinates.

## Fork delta

0.13.0 使用上游的 Qt Quick 损伤树、按输出的帧调度、缓冲区历史及 DConfig 调试开关，
并适配 Qt 6.12 的私有 ABI 与 QRhi。Vulkan 和原生 GLES2 默认启用局部重绘；
设置 `WAYLIB_DAMAGE=off` 可回退到完整绘制。显式 Vulkan 后端与自动选后端的策略仍分属两个提交；
渲染缓冲区获取/释放接入上游的 `prepareVulkanRenderTarget()`/`finishRenderTarget()` 生命周期与每帧一次 GPU 等待。

启动器独立缓存壁纸模糊，翻页时可复用；壁纸、尺寸或效果参数改变时刷新。全屏启动器
layer surface 映射期间按输出隐藏被覆盖的 workspace 窗口及其背景效果，锁屏隐藏状态保持
独立，取消映射、锁屏层隐藏或 cover 销毁时恢复。窗口背景模糊仅在采样内容和映射可确认
不变时复用快照；背景损伤、未知渲染范围、重采样或输出恢复时重新抓取。
RPM 另行应用的补丁仅修正锁屏标志的备用资源地址。

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan rendering for Qt Quick, selectable with `WLR_RENDERER=vulkan`,
  including a Waylib-owned QRhi backdrop blur pipeline for traditional
  QML blur (Qt MultiEffect-equivalent 3-5 level dithered pyramid,
  analytic SDF rounded/region mask, direct canvas subrect sampling with
  item-edge texel clamping, cached active-pass composite reuse), Vulkan
  cache-aware damage widening/partial-scissor reuse, Vulkan-only removal
  of 2D QML depth/stencil and ExternalContent secondary command buffers,
  and a cached steady-state cursor plane fast path (static cursor
  frames and position-only moves skip cursor buffer rendering,
  `set_cursor` and GPU synchronization; a sole cursor layer skips the
  generic layer test), deferred cursor-plane `set_cursor` only for
  content/size/hotspot updates, cursor-plane `IN_FENCE_FD` async commit
  via `wlr_output_cursor_in_fence_supported()` with synchronous fallback
  when unsupported, after-GPU retirement of replaced primary/cursor
  swapchains, pending-mode primary swapchain configuration, failed-plane
  fallback and retry after cursor detach, idle hardware-cursor movement
  and out-of-bounds hotspot fallback on top of upstream cursor
  capture/mirror rendering; GLES2 backend implementation remains
  unchanged and the fast path is gated to QRhi Vulkan;
- reduced per-frame Vulkan client-texture churn and buffer-release
  latency: same-format/size updates recycle the exact-view QRhiTexture
  wrapper in place (new VkImageView, bumped generation, old view
  destroyed after its last-active frame fence), same-texture buffer
  changes retire only the old buffer reference, replaced wrappers retire
  during scene sync at the old wrapper's last-active frame slot, and
  device-resource teardown runs before QRhi destroys the VkDevice;
- Vulkan-only automatic adaptive sync (VRR) on physical DRM outputs:
  enable VRR automatically by default when the hardware reports
  `vrr_capable` and the desired mode/scale/transform pass the state test,
  without requiring a manual toggle; keep the same mode with adaptive
  sync disabled on test/commit rejection, retry failed multi-head commits
  without VRR, persist only explicit output-management changes in the
  per-output `vulkanAdaptiveSyncPolicy` key (auto/enabled/disabled,
  default auto), and keep automatic results out of the legacy
  `adaptiveSyncEnabled` key used by GLES2, Pixman and non-DRM outputs;
- Vulkan surface frame callbacks complete at output frame/page-flip
  completion instead of commit submission, using the presentation
  timestamp when available; GLES2 keeps immediate renderEnd callbacks.
  Sampled Vulkan presentation feedback reports refresh=0 to
  `wp_presentation` v1 clients while adaptive sync is enabled and clears
  the zero-copy flag for composited content;
- automatic renderer selection that prefers Vulkan, then hardware GLES2
  and finally Pixman, while honoring explicit overrides and skipping
  pre-1.3 NVIDIA devices on the automatic Vulkan path;
- Qt 6.12 scene graph and QRhi adaptations for upstream partial redraws,
  including nested layer rendering, retained Pixman damage and Vulkan
  target retirement across VT changes;
- multi-output enable-before-disable transactions with rollback, ordered
  mirror groups that repaint when idle, rotations and fractional scaling,
  pointer input at negative layout coordinates, and CRTC recovery after
  returning to the compositor's VT;
- output-aware absolute input mapping: touch/tablet and backend-tied nested
  Wayland/X11 absolute pointers follow output rotation, primary-output changes,
  seat reattachment and output removal without constraining relative pointers;
- internal DSI/eDP/LVDS backlight matching for a unique external I2C backlight
  device without `device/connector_id` (such as KTZ8866), with exact
  connector-id matching kept first and safe sysfs error handling;
- backend-specific backdrop textures and synchronization, and mirror source
  changes that preserve window ownership;
- X11 layer and transient ordering using upstream's stacking helpers,
  oversized popup bounds and classification of untyped transient menus;
- fractional DPI handling for Electron/Chromium via XSETTINGS
  `Gdk/UnscaledDPI`;
- input-method seat keyboard-filter routing, session isolation, IME socket
  reconnection and caret/window geometry tracking across outputs, on top of
  upstream text-input and input-popup lifecycle fixes; tagged candidate
  panels do not participate in compositor interactive resizing;
- Show Desktop cancellation scoped to the windows it hid, with activation
  revalidation when modal dialogs or focus owners change;
- one seat commit for nested-popup focus, pointer implicit grabs across Qt
  hover changes, cursor enter-serial validation, drag release and drag-icon
  teardown tied to `wlr_drag_icon`;
- generic Vulkan DMA-BUF texture modifier max-extent filtering folded into
  `feat(vulkan): enhance the Vulkan backend`: query each advertised modifier
  with the exact dde-wlroots import parameters (external DMA-BUF memory,
  DRM format modifier, `SAMPLED|TRANSFER_SRC` usage and mutable-sRGB format
  list with non-mutable fallback), require `IMPORTABLE`, and drop only
  modifiers strictly dominated in width and height by another modifier of the
  same format; stale surface-buffer rejection after a failed import also
  avoids large-window corruption;
- partial `ext-background-effect-v1` blur regions and cached Launchpad wallpaper effects;
- the cursor-provider sampling crash fix folded into
  `feat(vulkan): enhance the Vulkan backend` after upstream replaced
  `CursorTextureProvider` with `WSGTextureProxyProvider`:
  `WSGTextureProxyProvider` forwards `hasTexture()` to its proxy, stale
  proxies are cleared when switching back to image cursors, cursor provider
  cleanup handles a missing window, and `prepareTextureSampling()` validates
  and caches the effective `QSGTexture`/`QRhiTexture`/wlroots texture before
  use;
- audited Vulkan/QRhi and QML hardening in the QML/Vulkan commit: signaled frame-fence
  SYNC_FD export handling, retained capture targets through deferred Vulkan
  retirement, `n_ignore_locks` accounting for clientSamples, Qt/wlroots
  device/queue validation, exact enabled instance extensions, fail-closed
  software/GPU renderer conflicts and 10-bit copy mismatches, QPointer-context
  blitter callbacks, serialized-format damage-clear pipeline cache, plain-text
  rendering of client titles/appIds, bounded appId configuration caches, and
  the lock-screen DTK Vulkan workaround;
- skip sessions whose shutdown has started when fanning out XSettings scale
  updates, preventing a queued apply() from racing XWayland teardown and raising
  SIGPIPE during logout/relogin;
- client-triggered Wayland protocol lifetime hardening: non-owning
  `wl_resource` references are tracked with `WlResourceDestroyWatcher`,
  detached seat/surface objects become inert and are skipped by lookup,
  wallpaper surfaces carry a real wlroots role object, layer-shell extension
  objects die with their wl_surface, invalid capture masks fail with
  `source_failed(other)`, and bare text-input surfaces are ignored safely;
- explicit `qt6-qt5compat` runtime requirement for DTK QML effects.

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
Treeland for the greeter and the user session. The RPM uses Clang `-O3`,
ThinLTO and LLD with `--lto-O3`.
