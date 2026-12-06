# deepin-ocr-plugin-manager packaging notes

Upstream: https://github.com/linuxdeepin/deepin-ocr-plugin-manager  
Source used by this spec: direct linuxdeepin upstream (1.0.1)  
Spec: `deepin-ocr-plugin-manager.spec`

## Patches

### `01-fedora-deps.patch`
The OCR manager links Debian's `opencv_mobile` and calls
`ncnn::Extractor::set_vulkan_compute()`. Fedora provides OpenCV 4 as
`opencv4.pc`, and current ncnn removed that per-extractor Vulkan switch
(network-level options are used instead). The patch switches to system
OpenCV and drops the obsolete block.

## Build notes

The model files are packaged in `seetaface-models`/the OCR data packages; this
package provides the plugin manager and inference glue.
