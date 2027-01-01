# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `a8aab8d1c085649bf6b6c1dee193cc1dcc603f01` (`a8aab8d`),
packaged as `treeland 0.13.0-5.20270101gita8aab8d.clang`.

The fork is rebased onto [`linuxdeepin/treeland` master (`0fcab324b`)](https://github.com/linuxdeepin/treeland/commit/0fcab324b1f83d2d74f1ae66fdd6c132efedc49d) at version 0.13.0, following the earlier `7a4636f37` update that adopted the WaylandServer refactor. The latest upstream cursor update splits output and cursor buffer rendering across `WSwapchainBufferRenderer` and `WCursorBufferRenderer`, keeps the wlroots cursor swapchain and `cursor_front_buffer` synchronized for capture, always enables the cursor layer and tracks software-cursor locks, and exposes the final composited frame through `WOutputViewport` so mirrored outputs include software cursors through `WSGTextureProxyProvider`. The local commits are rewrapped on top; the local QML output object metatype fix remains dropped because upstream provides the same patch and test via [`linuxdeepin/treeland#1925`](https://github.com/linuxdeepin/treeland/pull/1925) (`ff3681ae`). The fork retains its local Vulkan renderer and render-buffer validation, automatic renderer selection, multi-output transactions and recovery, XWayland stacking, input-method routing/state, input-popup geometry, Show Desktop protection, QML damage/backdrop caching, and the session/lock-screen output-content invalidation and XWayland-disabled guards adapted to the moved WaylandServer interfaces. Absolute input devices are bound to their output so wlroots applies the output transform: touch and backend-tied absolute pointers follow output rotation, primary-output changes, seat reattachment and output removal, while relative pointers remain in layout coordinates.

## Fork delta

0.13.0 使用上游的 Qt Quick 损伤树、按输出的帧调度、缓冲区历史及 DConfig 调试开关，
并适配 Qt 6.12 的私有 ABI 与 QRhi。Vulkan 和原生 GLES2 默认启用局部重绘；
设置 `WAYLIB_DAMAGE=off` 可回退到完整绘制。显式 Vulkan 后端与自动选后端的策略仍分属两个提交；
渲染缓冲区获取/释放接入上游的 `prepareVulkanRenderTarget()`/`finishRenderTarget()` 生命周期与每帧一次 GPU 等待。

启动器独立缓存壁纸模糊，翻页时可复用；壁纸、尺寸或效果参数改变时刷新。窗口背景模糊
仅在采样内容和映射可确认不变时复用快照；背景损伤、未知渲染范围、重采样或输出恢复时重新抓取。
RPM 另行应用的补丁修正锁屏标志的备用资源地址，并补齐关机信号处理与 systemd 调度策略。

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan rendering for Qt Quick, selectable with `WLR_RENDERER=vulkan`,
  including deferred cursor-plane `set_cursor` until GPU completion,
  after-GPU retirement of replaced primary/cursor swapchains, pending-mode
  primary swapchain configuration, failed-plane fallback and retry after
  cursor detach, idle hardware-cursor movement and out-of-bounds hotspot
  fallback on top of upstream cursor capture/mirror rendering;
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

### Patch1: [`04-shutdown-lifecycle.patch`](04-shutdown-lifecycle.patch)

处理 Treeland 的关机生命周期与调度策略：

- 在 `src/main.cpp` 安装 SIGTERM/SIGINT/SIGHUP 处理：信号只写 socketpair，由
  `QSocketNotifier` 在 Qt 事件循环里调用现有的 `Treeland::quit()`，正常销毁
  QML/WaylandServer/WServer/WBackend 并关闭 DRM fd 和 libseat 连接；VT 的
  `KD_TEXT` 交还仍由 dde-seatd 在该进程退出后完成。
- 从 `treeland.service` 移除 `CPUSchedulingPolicy=rr`、
  `CPUSchedulingPriority=20`、`Nice=-20`、`CPUWeight=10000`、`IOWeight=10000`、
  `IOSchedulingClass=realtime` 和 `IOSchedulingPriority=0`。systemd 会把整进程
  调度策略继承给所有 Treeland 线程、Xwayland 和 wallpaper factory；在 RT 节流
  关闭时任何忙循环都可能饿死 systemd/journald/DDM。KWin 的基线是普通进程保持
  CFS，只在进程内给少数线程设置最低优先级 SCHED_RR + SCHED_RESET_ON_FORK。
- 增加 `BindsTo=dde-seatd.service`，确保 dde-seatd 意外停止时 Treeland 不会继续
  在没有 seat/VT/DRM 管理者的情况下运行。

The patch handles Treeland's shutdown lifecycle and scheduling policy:

- Install SIGTERM/SIGINT/SIGHUP handling in `src/main.cpp`. The signal handler
  only writes to a socketpair; a `QSocketNotifier` calls the existing
  `Treeland::quit()` in the Qt event loop so `QmlEngine`, `WaylandServer`,
  `WServer` and `WBackend` are destroyed normally, closing DRM fds and the
  libseat connection. Returning the VT to KD_TEXT remains dde-seatd's job
  after the Treeland process exits.
- Remove `CPUSchedulingPolicy=rr`, `CPUSchedulingPriority=20`, `Nice=-20`,
  `CPUWeight=10000`, `IOWeight=10000`, `IOSchedulingClass=realtime` and
  `IOSchedulingPriority=0` from `treeland.service`. systemd propagates these
  to every Treeland thread, Xwayland and the wallpaper factory; with RT
  throttling disabled a busy loop could starve systemd, journald and DDM.
  KWin's baseline keeps normal processes on CFS and only raises selected
  threads in-process to the minimum SCHED_RR priority with
  SCHED_RESET_ON_FORK.
- Add `BindsTo=dde-seatd.service` so Treeland cannot remain active without
  its seat/VT/DRM manager.

## Build notes

The bundled Waylib requires Qt 6.12 or newer, including the Qt Quick and Qt GUI
private development packages. Treeland also builds against `dde-wlroots-devel >=
0.20.2-16` and the DTK declarative/system settings modules. The spec uses
`pkgconfig(udev)` to locate the backlight helper and rules directory. DDM starts
Treeland for the greeter and the user session. The RPM uses Clang `-O3`,
ThinLTO and LLD with `--lto-O3`.
