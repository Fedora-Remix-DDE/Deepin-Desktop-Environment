# deepin-music packaging notes

Upstream: https://github.com/linuxdeepin/deepin-music  
Source used by this spec: direct linuxdeepin upstream (7.0.74)  
Spec: `deepin-music.spec`

## Patches

### `01-use-pic-for-shared-lib.patch`
The project builds shared libraries but forces `-fPIE` in its release flags.
Fedora's linker rejects some PIE relocations in a shared object. The patch
uses `-fPIC` in the affected branches while leaving the executable link flags
(`-pie`) intact for the application binary.

## Build notes

Music playback uses Fedora's VLC/`libvlc`, TagLib, FFmpeg and SDL2;
`mpris-qt6` is packaged separately.
