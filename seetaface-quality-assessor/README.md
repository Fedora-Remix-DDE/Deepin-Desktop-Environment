# seetaface-quality-assessor packaging notes

Upstream: https://github.com/linuxdeepin/seetaface-quality-assessor  
Source used by this spec: direct linuxdeepin fork of the SeetaFace module,
pinned commit `4ea33f03e9dac73a21502f1f69fcb0c0f0dd7ce0` (`4ea33f03`)  
Spec: `seetaface-quality-assessor.spec` — packaged as
`seetaface-quality-assessor 3.0.0-0.3.20251122git4ea33f03`

## 补丁说明 / Patches

### Patch0: [`01-install-prefix.patch`](01-install-prefix.patch)

上游用 `CACHE ... FORCE` 把 `CMAKE_INSTALL_PREFIX` 固定到源码树旁的 `build/` 目录。
补丁保留 `FORCE`，将固定值改为 `/usr`，让库和头文件安装到 `%{buildroot}/usr` 下，
使 RPM 文件清单能找到它们。

Upstream forces `CMAKE_INSTALL_PREFIX` to `${SOLUTION_DIR}/../build`.
The patch retains `CACHE ... FORCE` but sets the value to `/usr` so the
libraries and headers land under `%{buildroot}/usr` where the RPM file
list expects them.

## Build notes

该模块供 `deepin-face` 使用。aarch64 下去掉 x86 专用选项 `-m64` 是 spec 的独立处理。

This module is part of the SeetaFace stack used by `deepin-face`. The
spec separately removes the x86-only `-m64` flag on aarch64.
