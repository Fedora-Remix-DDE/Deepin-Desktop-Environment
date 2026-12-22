# dtk6ocr packaging notes

Upstream: https://github.com/linuxdeepin/dtkmultimedia  
Source used by this spec: direct linuxdeepin upstream (6.0.5)  
Spec: `dtk6ocr.spec`

This package builds only the `dtk6ocr` module from the dtkmultimedia source
tree. It provides the `Dtk::Ocr::DOcr` API, the built-in PaddleOCR v2/v5
plugins and the OCR models under `/usr/share/libdtk6ocr/`. The multimedia
widget/recording modules and the onnxruntime-based table recognizer are not
needed by `deepin-ocr` and are not built here.

## 补丁说明 / Patches

### Patch0: [`01-build-only-ocr.patch`](01-build-only-ocr.patch)

为 `src/CMakeLists.txt` 增加 `DTK_OCR_ONLY` 选项，只构建 OCR 模块，跳过
multimedia、multimediawidgets 和依赖 onnxruntime 的 tablerecognizer。

Adds a `DTK_OCR_ONLY` option to `src/CMakeLists.txt` so the spec can build
only the OCR module and skip the multimedia/widget modules and the
onnxruntime-based table recognizer.

### Patch1: [`02-fedora-opencv-ncnn.patch`](02-fedora-opencv-ncnn.patch)

通过 pkg-config 使用 Fedora 的 `opencv4`，取代缺失的 `opencv_mobile`；同时
删除当前 ncnn 已移除的 `Extractor::set_vulkan_compute()` 调用，让识别实例
沿用网络级 Vulkan 设置。

Uses Fedora's `opencv4.pc` instead of the missing Debian `opencv_mobile`
package, and removes the obsolete per-extractor `set_vulkan_compute()` call
removed from current ncnn releases.

### Patch2: [`03-fix-shared-linker-flags.patch`](03-fix-shared-linker-flags.patch)

给 `CMAKE_SHARED_LINKER_FLAGS` 的变量展开加引号，避免 Fedora `rpmbuild`
注入带空格的 `LDFLAGS` 后被 CMake 展开成带分号的参数列表，导致链接命令把
`-Wl,--as-needed` 当成单独命令执行。

Quotes the `CMAKE_SHARED_LINKER_FLAGS` expansion so Fedora's `LDFLAGS` are
not turned into a semicolon-separated list that makes the linker command
execute `-Wl,--as-needed` as a separate shell command.
