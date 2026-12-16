# dde-shell packaging notes

Upstream: https://github.com/linuxdeepin/dde-shell  
Source used by this spec: `Fedora-Remix-DDE/dde-shell` branch `fix/crash`,
rebased on upstream `master` commit `da8114f6` (post-6.3.0)  
Spec: `dde-shell.spec`

## Patches

### `01-optional-examples.patch`
The example plugins are not installed and pull in `OpenGL::GLX`. Fedora's
CMake module puts `/usr/include` into that target's interface include
directories, which breaks libstdc++'s `#include_next <stdlib.h>`.
`BUILD_EXAMPLES` defaults to OFF and the examples are only built when asked.

### `02-strip-usr-include.patch`
Fedora's `FindOpenGL` and `FindX11` imported targets also carry
`/usr/include` as an explicit system include directory. GCC then skips the
normal libstdc++ include chain. The patch removes only that redundant entry
from the affected imported targets after Qt creates them.

### `03-tray-popup-lifecycle.patch`
When a tray popup's `shellSurface` is destroyed, the QML popup object can
outlive it and keep a stale surface. The patch closes the tooltip, menu and
sub-popup when their `shellSurface` emits `aboutToDestroy`, preventing
use-after-destroy state in the dock.

## Build notes

The first two patches are Fedora build adaptations; the third is a dock
runtime fix.  Upstream 6.3.0 now sets `WA_TranslucentBackground` before
`winId()` in `TreeLandDockWakeUpArea`, so the former
`04-fix-hidden-dock-black-band.patch` is gone.

The `fix/crash` branch additionally carries two local runtime fixes on top
of upstream master: safe tray popup/menu teardown and a proper panel window
for the taskbar application menu.  The branch is rebased onto upstream
`master` so the packaging also receives the post-6.3.0 dock card-resize and
Wayland display-mode fixes.  The package installs the shell, panels, dock
and QML modules.
