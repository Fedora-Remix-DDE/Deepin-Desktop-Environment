# deepin-screen-recorder packaging notes

Upstream: https://github.com/linuxdeepin/deepin-screen-recorder  
Source used by this spec: direct linuxdeepin upstream (6.7.4)  
Spec: `deepin-screen-recorder.spec`

## Patches

### `01-use-qt-host-tools.patch`
Upstream hard-codes `/usr/lib/qt6/bin/lupdate` and `lrelease` and enables
`update_translations`. Fedora's Qt tools live in `%{_qt6_bindir}`; the patch
uses `$$[QT_HOST_BINS]` and builds only the shipped translations.

### `03-use-system-libs.patch`
Fedora does not provide the Debian `opencv_small` bundle. The patch links
FFmpeg, PortAudio, libv4l, OpenCV 4 and libudev through pkg-config, enables the
Deepin 25 OCR/scroll feature set explicitly, and uses Fedora's Qt host
`lrelease`. This keeps the Treeland screenshot/recording path functional.

### `04-fix-desktop-entry.patch`
`NotShowIn=DeepinTablet` is not a valid desktop-entry list; it must be
semicolon-terminated. The patch writes `NotShowIn=X-DeepinTablet;` so desktop
parsers handle it correctly.

### `05-drop-x86-multiarch-includes.patch`
The source unconditionally added the Debian x86_64 Qt include path, and the
unit-test project added an x86_64 glib path. Neither exists on Fedora and
neither belongs in an architecture-neutral build. The patch removes both.

## Build notes

The package uses qmake6 and Fedora's system FFmpeg/OpenCV/GStreamer stack.
