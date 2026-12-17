# deepin-compressor packaging notes

Upstream: https://github.com/linuxdeepin/deepin-compressor  
Source used by this spec: direct linuxdeepin upstream (6.5.43)  
Spec: `deepin-compressor.spec`

## 补丁说明 / Patches

### Patch0: [`01-fix-small-deflate.patch`](01-fix-small-deflate.patch)

`pzip` 的快速 Deflate 编码器可能把极小的输入编码成解压后为零字节的数据流，
导致 ZIP 的 CRC 校验失败。补丁将不超过 32 字节的数据块按 Deflate 的原样存储格式写出。

The custom fast deflate encoder emitted a valid stream that decoded to zero
bytes for very small inputs (under 20 bytes), so ZIPs produced by `pzip`
failed CRC checks. Blocks of up to 32 bytes are now stored verbatim.

### Patch1: [`02-use-libzip-for-extraction.patch`](02-use-libzip-for-extraction.patch)

`pzip` 只能新建压缩包。补丁在读取或追加时排除它，不再要求 MIME 名恰好等于
`application/zip`。这样 ZIP 子类型也能交给 libzip 列出内容、解压和追加文件。

`pzip` can only create archives. The plugin selector now excludes it for
reads and appends without requiring an exact `application/zip` MIME match.
ZIP subtypes can therefore use libzip for listing, extraction and appends.

### Patch2: [`03-fix-plugin-library-path.patch`](03-fix-plugin-library-path.patch)

加载器原先只添加 `/usr/lib`，在 Fedora 上可能找不到解压插件。补丁把 Qt 报告的
`QLibraryInfo::LibrariesPath` 加入搜索路径，让加载器找到 `/usr/lib64/deepin-compressor/plugins`
中的插件，同时保留原有目录作为后备。

The plugin loader hard-coded `/usr/lib`. Fedora installs the private plugins
under `/usr/lib64/deepin-compressor/plugins`, so the patch adds Qt's
`QLibraryInfo::LibrariesPath` while keeping the `/usr/lib` fallback.

## Build notes

The package uses Fedora's libzip, zlib and OpenSSL rather than the Debian
bundles. The deflate and libzip fixes are runtime correctness fixes; the
library-path fix is Fedora-specific.
