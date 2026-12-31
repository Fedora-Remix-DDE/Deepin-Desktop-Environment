# dde-shell packaging notes

- Upstream: https://github.com/linuxdeepin/dde-shell
- Source used by this spec: `Fedora-Remix-DDE/dde-shell-enhanced` branch `fix/crash`, rebased on upstream 6.3.3 (`c08935e5`) and pinned at `3f6fa5dd`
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

**分支改动 / Fork delta:** `fix/crash`（`3f6fa5dd`）基于上游 6.3.3 标签（`c08935e5`），
在上游 6.3.3 的显示 OSD、X11 dock、弹窗和通知修复之上保留 11 个本地修复提交：
托盘弹出窗口销毁生命周期与任务栏应用菜单的面板窗口；OpenGL/X11 冗余 `/usr/include` 清理；
托盘 surface 销毁时关闭弹窗；layer-shell 窗口重建与 configure 生命周期、插件 surface/XEmbed
回调生命周期、foreign toplevel 句柄空指针防护，托盘移除和弹窗/菜单/子窗口生命周期修复、
任务栏默认图标缩放修复，以及通过公开 `QWindow` 生命周期重建 layer-shell 窗口以避免悬空
`wl_surface` 的修复。上游 PR 为 linuxdeepin/dde-shell#1958。

The `fix/crash` branch (`3f6fa5dd`) is rebased onto upstream tag `6.3.3`
(`c08935e5`) and keeps 11 local runtime fixes on top: safe tray popup/menu
teardown, a proper panel window for the taskbar application menu, removal of
the redundant `/usr/include` from OpenGL/X11 targets, tray popup close on
surface destruction, layer-shell recreation/configure lifetime guards, plugin
surface and XEmbed callback lifetime fixes, foreign toplevel handle guards,
tray removal/popup/menu/window lifetime fixes, generic taskbar icon sizing
under fractional scaling, and layer-shell window recreation through the public
QWindow lifecycle to avoid stale `wl_surface` use.  The package installs the
shell, panels, dock and QML modules.

## Generic task icon under fractional scaling

Bloom does not ship `application-default-icon`; `D.DciIcon` therefore used
`DQuickDciIconProvider::invalidIcon()`, whose QIcon pixmap pixel size was
reported as the logical size and rendered `application-x-desktop` at DPR
times the requested size. The task manager now uses `application-x-desktop`
as its default icon name so it is loaded through the normal theme icon path
and scaled correctly.
