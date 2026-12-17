# deepin-pdfium packaging notes

Upstream: https://github.com/linuxdeepin/deepin-pdfium  
Source used by this spec: direct linuxdeepin upstream (1.5.8)  
Spec: `deepin-pdfium.spec`

## 补丁说明 / Patches

### Patch0: [`01-backport-reader-api.patch`](01-backport-reader-api.patch)

把阅读器内置版本的两个接口移植到系统 `deepin-pdfium` 1.5.8：
`DPdfDoc::fileIdentifier()` 以十六进制返回 PDF 永久标识，
`DPdfPage::imageObjectRects()` 返回已按页面旋转和输出尺寸换算的图片像素边界。
这样 `deepin-reader` 6.6 可以直接使用系统库，不必再构建一份私有副本。

`deepin-reader` 6.6 calls `DPdfDoc::fileIdentifier()` and
`DPdfPage::imageObjectRects()`, which exist in the copy of deepin-pdfium
bundled with the reader but not in the 1.5.8 release. The patch backports both
APIs (the permanent PDF trailer ID in hex and image bounds in rotated,
scaled output pixels) so the system library can replace the bundled copy.

## Build notes

The package builds the bundled PDFium engine. The backport is API-only and
does not change rendering behaviour.
