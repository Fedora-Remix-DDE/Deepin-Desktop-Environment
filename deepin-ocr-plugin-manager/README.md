# deepin-ocr-plugin-manager packaging notes

Upstream: https://github.com/linuxdeepin/deepin-ocr-plugin-manager  
Source used by this spec: direct linuxdeepin upstream (1.0.1)  
Spec: `deepin-ocr-plugin-manager.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-deps.patch`](01-fedora-deps.patch)

通过 pkg-config 使用 Fedora 的 `opencv4`，取代缺失的 `opencv_mobile`。
同时删除当前 ncnn 已移除的 `Extractor::set_vulkan_compute()` 调用，
让 PaddleOCR 的推理实例沿用网络级 Vulkan 设置，解决新版 ncnn 下的编译错误。

The OCR manager links Debian's `opencv_mobile` and calls
`ncnn::Extractor::set_vulkan_compute()`. Fedora provides OpenCV 4 as
`opencv4.pc`, and current ncnn removed that per-extractor Vulkan switch
(network-level options are used instead). The patch switches to system
OpenCV and drops the obsolete block.

## Build notes

The runtime package installs the plugin manager library and its data under
`/usr/share/deepin-ocr-plugin-manager/`. The development package requires
the ncnn and OpenCV headers.
