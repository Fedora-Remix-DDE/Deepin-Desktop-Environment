# deepin-ocr packaging notes

Upstream: https://github.com/linuxdeepin/deepin-ocr  
Source used by this spec: direct linuxdeepin upstream (6.6.2)  
Spec: `deepin-ocr.spec`

`deepin-ocr` provides the `com.deepin.Ocr` D-Bus service and the OCR result
window used by `deepin-screen-recorder` and `deepin-image-viewer`. It loads
the local OCR engine from `dtk6ocr` (PaddleOCR v2/v5 plugins and models); it
does not depend on UOS AI or `com.deepin.copilot`.

## 补丁说明 / Patches

### Patch0: [`01-drop-unused-inferenceengine.patch`](01-drop-unused-inferenceengine.patch)

上游 CMake 仍要求 `ncnn` 和 `opencv_mobile` 的 pkg-config 模块，但当前
`deepin-ocr` 源码已不再直接包含或链接它们（推理由 `dtk6ocr` 提供）。补丁
删除这个未使用的依赖，避免在 Fedora 上因缺少 `opencv_mobile` 无法配置。

The upstream CMake configuration still requires the `ncnn` and
`opencv_mobile` pkg-config modules even though the current source no longer
includes or links them directly (the OCR engine comes from `dtk6ocr`). The
patch removes that unused dependency so Fedora can configure without the
Debian-only `opencv_mobile` bundle.
