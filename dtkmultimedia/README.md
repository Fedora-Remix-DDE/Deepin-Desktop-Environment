# dtk6multimedia packaging notes

Upstream: https://github.com/linuxdeepin/dtkmultimedia  
Source used by this spec: direct linuxdeepin upstream (6.0.5)  
Spec: `dtk6multimedia.spec`

The source package follows the upstream repository name `dtkmultimedia` and
builds all three modules from the 6.0.5 tag:

- `dtk6multimedia` / `dtk6multimedia-devel`: multimedia and multimedia widget
  libraries;
- `dtk6ocr` / `dtk6ocr-devel`: `Dtk::Ocr::DOcr`, built-in PaddleOCR v2/v5
  plugins and models under `/usr/share/libdtk6ocr/`;
- `dtk6tablerecognizer` / `dtk6tablerecognizer-devel`: table recognition
  library and ONNX model under `/usr/share/libdtk6tablerecognizer/`.

`dtk6ocr` is a subpackage of this source package; it is not a separate
upstream repository.

## 补丁说明 / Patches

### Patch0: [`01-fedora-opencv-ncnn.patch`](01-fedora-opencv-ncnn.patch)

通过 pkg-config 使用 Fedora 的 `opencv4`，取代缺失的 `opencv_mobile`；同时
删除当前 ncnn 已移除的 `Extractor::set_vulkan_compute()` 调用，让识别实例
沿用网络级 Vulkan 设置。OCR 和表格识别两个模块都使用系统 OpenCV 4。

Uses Fedora's `opencv4.pc` instead of the missing Debian `opencv_mobile`
package in both OCR and table recognition, and removes the obsolete
per-extractor `set_vulkan_compute()` call removed from current ncnn releases.

### Patch1: [`02-fix-shared-linker-flags.patch`](02-fix-shared-linker-flags.patch)

给 `CMAKE_SHARED_LINKER_FLAGS` 的变量展开加引号，避免 Fedora `rpmbuild`
注入带空格的 `LDFLAGS` 后被 CMake 展开成带分号的参数列表，导致链接命令把
`-Wl,--as-needed` 当成单独命令执行。

Quotes the `CMAKE_SHARED_LINKER_FLAGS` expansion so Fedora's `LDFLAGS` are
not turned into a semicolon-separated list that makes the linker command
execute `-Wl,--as-needed` as a separate shell command.

### Patch2: [`03-ffmpeg9-compat.patch`](03-ffmpeg9-compat.patch)

新增一个很小的 `ffmpegcompat.h` 兼容层，在 FFmpeg 7.1 及以上使用
`avcodec_get_supported_config()` 查询采样格式和采样率，在旧版本回退到
`AVCodec` 字段，并修复 `encoder.c` 与 `daudioencoderinterface.cpp` 在
FFmpeg 9 下访问已删除 `sample_fmts` / `supported_samplerates` 的编译错误。
这不是完整 FFmpeg 抽象层，只集中封装本次涉及的配置查询 API。

Adds a small `ffmpegcompat.h` compatibility shim that uses
`avcodec_get_supported_config()` on FFmpeg 7.1+ and falls back to the old
`AVCodec` fields on older releases, fixing the removed `sample_fmts` /
`supported_samplerates` accesses in `encoder.c` and
`daudioencoderinterface.cpp` on FFmpeg 9. This is a targeted compatibility
shim, not a full FFmpeg abstraction layer.

### Patch3: [`04-mpv-soname.patch`](04-mpv-soname.patch)

Fedora 45 的 mpv-libs 提供 `libmpv.so.2`，不再提供 `libmpv.so.1`。补丁将
硬编码的 `libmpv.so.1` 查找改为按 `libmpv.so*` 查找，并让
`DCompositeManager::isMpvExists()` 接受任意版本的 libmpv，同时保护析构中的
`mpv_terminate_destroy` 空指针调用。

Fedora 45 ships `libmpv.so.2` instead of `libmpv.so.1`. The patch resolves
`libmpv.so*` dynamically, lets `DCompositeManager::isMpvExists()` accept any
libmpv soname, and guards the `mpv_terminate_destroy` call against a null
function pointer.
