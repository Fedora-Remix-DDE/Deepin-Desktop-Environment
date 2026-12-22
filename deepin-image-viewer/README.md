# deepin-image-viewer packaging notes

- Upstream: https://github.com/linuxdeepin/deepin-image-viewer
- Source used by this spec: direct linuxdeepin upstream (6.1.9)
- Spec: `deepin-image-viewer.spec`

## 补丁说明 / Patches

### Patch0: [`01-system-opencv.patch`](01-system-opencv.patch)

将推理模块的 pkg-config 依赖从 `opencv_mobile` 改为 Fedora 提供的 `opencv4`，
保留 `ncnn`。这样可以用系统 OpenCV 构建，不再依赖 Debian 的移动版 OpenCV。

Fedora provides OpenCV 4 as `opencv4.pc`, not the Debian `opencv_mobile`
bundle. The viewer only uses the core and imgproc modules, so the patch
switches the pkg-config dependency to `opencv4` alongside `ncnn`.

## Build notes

**上游已修复 / Fixed upstream:** 6.1.8 的 xraw 插件已自行检查空设备，枚举图片格式时
不再解引用空指针，已移除 `02-raw-plugin-null-device.patch`。

The former `02-raw-plugin-null-device.patch` is no longer needed: upstream
6.1.8 checks for a null device in the xraw `capabilities()` path itself.

6.1.9 renders SVG files through DTK's `DSvgRenderer` and links
`Dtk6::Gui`, so the spec declares `cmake(Dtk6Gui)` explicitly. It also resumes
animated images when the asynchronously loaded source becomes ready.

The live-text OCR path uses the separately packaged
`deepin-ocr-plugin-manager` with Fedora's ncnn/OpenCV, while the toolbar
"识别文字" action calls the `com.deepin.Ocr` D-Bus service provided by
`deepin-ocr`.
