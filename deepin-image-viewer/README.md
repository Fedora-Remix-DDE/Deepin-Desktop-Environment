# deepin-image-viewer packaging notes

Upstream: https://github.com/linuxdeepin/deepin-image-viewer  
Source used by this spec: direct linuxdeepin upstream (6.1.8)  
Spec: `deepin-image-viewer.spec`

## Patches

### `01-system-opencv.patch`
Fedora provides OpenCV 4 as `opencv4.pc`, not the Debian `opencv_mobile`
bundle. The viewer only uses the core and imgproc modules, so the patch
switches the pkg-config dependency to `opencv4`.

The former `02-raw-plugin-null-device.patch` is no longer needed: upstream
6.1.8 checks for a null device in the xraw `capabilities()` path itself.

## Build notes

The OCR path uses the separately packaged `deepin-ocr-plugin-manager` and
Fedora's ncnn/OpenCV.
