# deepin-pdfium packaging notes

Upstream: https://github.com/linuxdeepin/deepin-pdfium  
Source used by this spec: direct linuxdeepin upstream (1.6.0)  
Spec: `deepin-pdfium.spec`

## 上游 1.6.0 重写 / Upstream 1.6.0 engine rewrite

1.6.0 replaces the bundled PDFium source tree with a self-developed C++17 PDF
engine (`src/engine/`).  The public headers still provide
`DPdfDoc::fileIdentifier()` and `DPdfPage::imageObjectRects()` (used by
deepin-reader), so the former `01-backport-reader-api.patch` and the
`src/3rdparty/pdfium` Clang workaround are no longer needed and were removed.
The library still has SOVERSION 1.  New build dependencies from upstream's
CMake are fontconfig and OpenSSL; the spec adds `pkgconfig(fontconfig)` and
`pkgconfig(openssl)` and passes `-DVERSION=%{version}`.

The package carries no local patches.
