# seetaface-quality-assessor packaging notes

Upstream: https://github.com/linuxdeepin/seetaface-quality-assessor  
Source used by this spec: direct linuxdeepin fork of the SeetaFace module,
pinned commit `4ea33f03e9dac73a21502f1f69fcb0c0f0dd7ce0` (`4ea33f03`)  
Spec: `seetaface-quality-assessor.spec` — packaged as
`seetaface-quality-assessor 3.0.0-0.3.20251122git4ea33f03`

## Patches

### `01-install-prefix.patch`
The upstream CMakeLists forces `CMAKE_INSTALL_PREFIX` to a build directory
inside the source tree. RPM must install into `%{buildroot}/usr`, so the patch
lets the caller-provided prefix win (the spec passes `/usr`).

## Build notes

This module is part of the SeetaFace stack used by `deepin-face`. On aarch64
the spec drops upstream's x86-only `-m64` flag and enables TenniS ARM/NEON in
`seetaface-tennis`.
