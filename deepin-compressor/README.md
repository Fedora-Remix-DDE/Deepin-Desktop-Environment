# deepin-compressor packaging notes

Upstream: https://github.com/linuxdeepin/deepin-compressor  
Source used by this spec: direct linuxdeepin upstream (6.5.41)  
Spec: `deepin-compressor.spec`

## Patches

### `01-fix-small-deflate.patch`
The custom fast deflate encoder emitted a valid stream that decoded to zero
bytes for very small inputs (under 20 bytes), so ZIPs produced by `pzip`
failed CRC checks. Blocks of up to 32 bytes are now stored verbatim.

### `02-use-libzip-for-extraction.patch`
The `clipzip` plugin is write-only: upstream removed the unsafe `punzip`
extractor and only installs `pzip`. The old skip logic depended on the MIME
name being exactly `application/zip`; the patch excludes `pzip` from every
read and append path so libzip always handles listing and extraction.

### `03-fix-plugin-library-path.patch`
The plugin loader hard-coded `/usr/lib`. Fedora installs the private plugins
under `/usr/lib64/deepin-compressor/plugins`, so the patch adds Qt's
`QLibraryInfo::LibrariesPath` while keeping the `/usr/lib` fallback.

## Build notes

The package uses Fedora's libzip, zlib and OpenSSL rather than the Debian
bundles. The deflate and libzip fixes are runtime correctness fixes; the
library-path fix is Fedora-specific.
