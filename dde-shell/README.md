# dde-shell packaging notes

Upstream: https://github.com/linuxdeepin/dde-shell  
Source used by this spec: `Fedora-Remix-DDE/dde-shell` branch `fix/crash`,
rebased on upstream `master` commit `da8114f6` (post-6.3.0)  
Spec: `dde-shell.spec`

## 补丁说明 / Patches

### Patch0: [`01-optional-examples.patch`](01-optional-examples.patch)

增加默认关闭的 `BUILD_EXAMPLES` 开关，让打包构建跳过不会安装的示例插件，
避免示例额外引入 `OpenGL::GLX`，触发 Fedora 上的头文件搜索顺序问题。

The example plugins are not installed and pull in `OpenGL::GLX`. Fedora's
CMake module puts `/usr/include` into that target's interface include
directories, which breaks libstdc++'s `#include_next <stdlib.h>`.
`BUILD_EXAMPLES` defaults to OFF and the examples are only built when asked.

### Patch1: [`02-strip-usr-include.patch`](02-strip-usr-include.patch)

从 OpenGL 和 X11 的 CMake 导入目标中移除显式的 `/usr/include`，保留其余搜索路径。
这样 GCC 仍按默认顺序查找系统头文件，修复 libstdc++ 通过 `#include_next` 找不到 `stdlib.h` 的问题。

Fedora's `FindOpenGL` and `FindX11` imported targets also carry
`/usr/include` as an explicit system include directory. GCC then skips the
normal libstdc++ include chain. The patch removes only that redundant entry
from the affected imported targets after Qt creates them.

### Patch2: [`03-tray-popup-lifecycle.patch`](03-tray-popup-lifecycle.patch)

托盘的提示框、菜单和子弹窗在 `shellSurface` 发出 `aboutToDestroy` 时主动关闭，
避免插件退出后留下空白弹窗。快捷面板将返回操作推迟到信号处理结束，并保证每个子页面只返回一次，
防止多个销毁通知导致重复退栈。

Tray tooltips, menus and sub-popups close on the surface's `aboutToDestroy`
signal, so their hosts no longer stay visible with missing content. The
quick panel defers navigation until the signal handler returns and handles
each subpage only once, preventing duplicate back operations.

## Build notes

**上游已修复 / Fixed upstream:** 6.3.0 已修复隐藏任务栏时唤醒区域出现黑边的问题，
旧补丁 `04-fix-hidden-dock-black-band.patch` 已移除。

Upstream 6.3.0 now sets `WA_TranslucentBackground` before
`winId()` in `TreeLandDockWakeUpArea`, so the former
`04-fix-hidden-dock-black-band.patch` is gone.

**分支改动 / Fork delta:** `fix/crash`（`0472220`）另外处理托盘条目移除时的对象销毁顺序，
并为任务栏应用菜单传入正确的面板窗口。这两项已经在源码分支中，和 Patch2 的 QML 关闭逻辑互补。

The `fix/crash` branch additionally carries two local runtime fixes on top
of upstream master: safe tray popup/menu teardown and a proper panel window
for the taskbar application menu.  The branch is rebased onto upstream
`master` so the packaging also receives the post-6.3.0 dock card-resize and
Wayland display-mode fixes.  The package installs the shell, panels, dock
and QML modules.
