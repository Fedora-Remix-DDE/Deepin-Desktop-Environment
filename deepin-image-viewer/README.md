# deepin-image-viewer packaging notes

Upstream: https://github.com/linuxdeepin/deepin-image-viewer  
Source used by this spec: direct linuxdeepin upstream (6.1.6)  
Spec: `deepin-image-viewer.spec`

## Patches

### `01-system-opencv.patch`
Fedora provides OpenCV 4 as `opencv4.pc`, not the Debian `opencv_mobile`
bundle. The viewer only uses the core and imgproc modules, so the patch
switches the pkg-config dependency to `opencv4`.

### `02-raw-plugin-null-device.patch`
`QImageReader::supportedImageFormats()` calls the RAW plugin's
`capabilities()` with a null device. The plugin dereferenced it, crashing
every Qt application that enumerates image formats, including Treeland. The
patch returns an empty capability set for a null device.

## Build notes

The OCR path uses the separately packaged `deepin-ocr-plugin-manager` and
Fedora's ncnn/OpenCV.
