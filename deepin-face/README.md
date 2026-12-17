# deepin-face packaging notes

Upstream: https://github.com/linuxdeepin/deepin-face  
Source used by this spec: direct linuxdeepin upstream (2.0.18)  
Spec: `deepin-face.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-paths.patch`](01-fedora-paths.patch)

从 qmake 工程移除写死的 `/usr/include/c++/8`，把 `/usr/lib/auto` 改为 `/usr/lib64`，
并链接 Fedora 提供的发行版库 `SeetaFaceAntiSpoofingX600`。这样构建时不会误用旧版 GCC
头文件或查找不存在的调试库 `SeetaFaceAntiSpoofingX600d`。

The qmake project drops the hard-coded GCC 8 include path, replaces
`/usr/lib/auto` with `/usr/lib64` and links `SeetaFaceAntiSpoofingX600`.
This avoids using obsolete headers and looking for the unavailable
debug library with the `d` suffix.

## Build notes

systemd 单元的安装路径由 spec 中单独的 `sed` 命令修正。
The spec separately moves the unit's install path from `/lib/systemd/system`
to `/usr/lib/systemd/system` with `sed`.

The service uses the full SeetaFace stack built in this repository. The
proprietary Deepin authentication binaries are not part of this package.
