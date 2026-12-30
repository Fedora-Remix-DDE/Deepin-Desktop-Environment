# deepin-compressor packaging notes

Upstream: https://github.com/linuxdeepin/deepin-compressor  
Source used by this spec: direct linuxdeepin upstream (6.6.0)  
Spec: `deepin-compressor.spec`

## 补丁说明 / Patches

### 上游 6.6.0 重构 / Upstream 6.6.0 backend rewrite

6.6.0 replaces the legacy dynamically-loaded archive plugins with compiled-in
archive backends under `src/archive/` (libzip, libarchive, minizip, sevenzip,
rar, single-file) and removes the old plugin loader.  The former patches
`02-use-libzip-for-extraction.patch` and `03-fix-plugin-library-path.patch`
targeted the removed plugin architecture and are dropped.  The package no
longer installs `%{_libdir}/deepin-compressor/plugins/`.

### Patch0: [`01-fix-small-deflate-close.patch`](01-fix-small-deflate-close.patch)

`pzip` 的快速 Deflate 编码器在流结束（`FlateWriter::close()`）时仍可能把不超过
32 字节的极小块编码成解码后为零字节的数据流，导致含小文件的 ZIP 在解压时 CRC
校验失败。6.6.0 在 `storeFast()` 中已经处理了小块，但在 `close()` 的最后一个块
没有处理；补丁把最后一个不超过 32 字节的块按 Deflate 的原样存储格式写出。

The custom fast deflate encoder can still emit a valid stream that decodes to
zero bytes for very small final blocks (<= 32 bytes) in `FlateWriter::close()`,
making ZIP archives with tiny files fail CRC checks.  Upstream 6.6.0 handles
small blocks in `storeFast()` but not the final block in `close()`; the patch
stores that final tiny block verbatim.

## Build notes

The package uses Fedora's libzip, libarchive, minizip, bzip2, xz, zlib and
OpenSSL.  The 6.6.0 backend rework is self-contained and needs no plugin path
adjustment on Fedora.
