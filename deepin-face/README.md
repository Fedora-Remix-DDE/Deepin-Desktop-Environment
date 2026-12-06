# deepin-face packaging notes

Upstream: https://github.com/linuxdeepin/deepin-face  
Source used by this spec: direct linuxdeepin upstream (2.0.18)  
Spec: `deepin-face.spec`

## Patches

### `01-fedora-paths.patch`
The upstream qmake project uses Debian paths and library names: it adds
`/usr/include/c++/8`, links `libSeetaFaceAntiSpoofingX600d` with the Debian
debug suffix, and installs the systemd unit under `/lib/systemd/system`.
Fedora provides the release library name and uses `/usr/lib64` plus
`/usr/lib/systemd/system`. The patch fixes the link line and the unit path
without changing the face-recognition logic.

## Build notes

The service uses the full SeetaFace stack built in this repository. The
proprietary Deepin authentication binaries are not part of this package.
