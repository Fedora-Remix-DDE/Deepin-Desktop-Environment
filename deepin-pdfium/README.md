# deepin-pdfium packaging notes

Upstream: https://github.com/linuxdeepin/deepin-pdfium  
Source used by this spec: direct linuxdeepin upstream (1.5.8)  
Spec: `deepin-pdfium.spec`

## Patches

### `01-backport-reader-api.patch`
`deepin-reader` 6.6 calls `DPdfDoc::fileIdentifier()` and
`DPdfPage::imageObjectRects()`, which exist in the copy of deepin-pdfium
bundled with the reader but not in the 1.5.8 release. The patch backports both
APIs (PDF trailer ID and image-object bounding boxes) so the system library
can replace the bundled copy.

## Build notes

The package builds the bundled PDFium engine. The backport is API-only and
does not change rendering behaviour.
