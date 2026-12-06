# dde-shell packaging notes

Upstream: https://github.com/linuxdeepin/dde-shell  
Source used by this spec: direct linuxdeepin upstream (6.2.2)  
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

### `04-fix-hidden-dock-black-band.patch`
The 15px smart-hidden dock wake-up strip called `winId()` before setting
`WA_TranslucentBackground`. The layer surface was therefore created with an
opaque XRGB buffer and painted a black band at the screen edge. The patch sets
the attribute before the native window is created.

## Build notes

The first two patches are Fedora build adaptations. The last two are dock
runtime fixes. The package installs the shell, panels, dock and QML modules.
