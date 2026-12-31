# dde-shell packaging notes

- Upstream: https://github.com/linuxdeepin/dde-shell
- Source used by this spec: `Fedora-Remix-DDE/dde-shell-enhanced` branch `fix/crash`, rebased on upstream 6.3.3 (`c08935e5`) and pinned at `70b471ed`
- Spec: `dde-shell.spec`

## 补丁说明 / Patches

### Patch0: [`01-optional-examples.patch`](01-optional-examples.patch)

增加默认关闭的 `BUILD_EXAMPLES` 开关，让打包构建跳过不会安装的示例插件，
避免示例额外引入 `OpenGL::GLX`，触发 Fedora 上的头文件搜索顺序问题。

The example plugins are not installed and pull in `OpenGL::GLX`. Fedora's
CMake module puts `/usr/include` into that target's interface include
directories, which breaks libstdc++'s `#include_next <stdlib.h>`.
`BUILD_EXAMPLES` defaults to OFF and the examples are only built when asked.

### 已并入分支的旧补丁 / Absorbed into fix/crash

- `02-strip-usr-include.patch`：从 OpenGL 和 X11 的 CMake 导入目标中移除显式的
  `/usr/include`，已作为独立提交并入 `fix/crash`。
- `03-tray-popup-lifecycle.patch`：托盘提示框、菜单和子弹窗在 `shellSurface`
  发出 `aboutToDestroy` 时主动关闭，快捷面板推迟返回并避免重复退栈，也已作为
  独立提交并入 `fix/crash`。

The former `02-strip-usr-include.patch` and `03-tray-popup-lifecycle.patch`
are now independent commits on `fix/crash`, so the spec only carries
`01-optional-examples.patch`.

## Build notes

**上游已修复 / Fixed upstream:** 6.3.0 已修复隐藏任务栏时唤醒区域出现黑边的问题，
旧补丁 `04-fix-hidden-dock-black-band.patch` 已移除。

Upstream 6.3.0 now sets `WA_TranslucentBackground` before
`winId()` in `TreeLandDockWakeUpArea`, so the former
`04-fix-hidden-dock-black-band.patch` is gone.

**分支改动 / Fork delta:** `fix/crash`（`70b471ed`）基于上游 6.3.3 标签（`c08935e5`），
在上游 6.3.3 之上按单一职责重新整理为 22 个提交（1 个纯重构、20 个独立修复和 1 个构建修正）：
共享 popup/menu/tooltip 窗口在隐藏时复用同一 Wayland 平台窗口和 `wl_surface`，不再反复
`close()`/`show()` 销毁重建 EGL/DTK 对象；Treeland tooltip 与 dock 的瞬态 child-popup 角色解耦，
tooltip 窗口不再初始化 DTK 装饰；popup 保持屏幕稳定、移除 `screenChanged` 反向回写、子菜单
`WaylandOutput` 宿主常驻并延迟 popup 激活到首帧之后；同时保留托盘弹窗在 surface 移除前关闭并
归还内容、通过公开 `QWindow` 生命周期重建 layer-shell 窗口、插件 surface/XEmbed/foreign
toplevel/xdg activation 生命周期修复、任务栏菜单锚定、通用任务栏图标缩放、唤醒区域与拖拽
overlay 清理等修复。上游 PR 为 linuxdeepin/dde-shell#1958。

The `fix/crash` branch (`70b471ed`) is rebased onto upstream tag `6.3.3`
(`c08935e5`) and is organized into 22 focused commits (one pure refactor, 20
independent fixes and one build fix): shared popup/menu/tooltip windows keep
and reuse their Wayland platform window and `wl_surface` while hidden instead
of destroying and recreating EGL/DTK objects on every `close()`/`show()`; the
Treeland tooltip is decoupled from the dock transient child-popup role and no
longer initializes DTK decoration; popups keep a stable screen, no longer
fight compositor `screenChanged` events, keep submenu `WaylandOutput` hosts
resident, and defer Wayland popup activation until the first frame; the branch
also keeps tray popup teardown before surface removal, layer-shell recreation
through the public `QWindow` lifecycle, plugin surface/XEmbed/foreign
toplevel/xdg activation lifetime fixes, taskbar menu anchoring, generic
taskbar icon sizing, and wake-up area/drag overlay cleanup.  The package
installs the shell, panels, dock and QML modules.

## Generic task icon under fractional scaling

Bloom does not ship `application-default-icon`; `D.DciIcon` therefore used
`DQuickDciIconProvider::invalidIcon()`, whose QIcon pixmap pixel size was
reported as the logical size and rendered `application-x-desktop` at DPR
times the requested size. The task manager now uses `application-x-desktop`
as its default icon name so it is loaded through the normal theme icon path
and scaled correctly.
