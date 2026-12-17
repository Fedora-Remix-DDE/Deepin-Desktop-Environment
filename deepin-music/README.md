# deepin-music packaging notes

Upstream: https://github.com/linuxdeepin/deepin-music  
Source used by this spec: direct linuxdeepin upstream (7.0.74)  
Spec: `deepin-music.spec`

## 补丁说明 / Patches

### Patch0: [`01-use-pic-for-shared-lib.patch`](01-use-pic-for-shared-lib.patch)

把 Release 配置中强制使用的 C/C++ 编译选项从 `-fPIE` 改为 `-fPIC`，
修复将目标文件链接为共享库时的重定位错误。应用程序的 `-pie` 链接选项仍保留。

The project builds shared libraries but forces `-fPIE` in its release flags.
Fedora's linker rejects some PIE relocations in a shared object. The patch
uses `-fPIC` in the affected branches while leaving the executable link flags
(`-pie`) intact for the application binary.

## Build notes

Music playback uses Fedora's VLC/`libvlc`, TagLib, FFmpeg and SDL2;
`mpris-qt6` is packaged separately.
