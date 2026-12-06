# deepin-voice-note packaging notes

Upstream: https://github.com/linuxdeepin/deepin-voice-note  
Source used by this spec: direct linuxdeepin upstream (6.6.10)  
Spec: `deepin-voice-note.spec`

## Patches

### `01-fedora-build-fixes.patch`
Qt 6.11 no longer includes `QJsonDocument` through `QJsonParseError`; the patch
adds the direct include. It also makes the translation script find Fedora's
`lupdate-qt6`/`lrelease-qt6` instead of assuming bare `lupdate`/`lrelease`
names.

## Build notes

The application builds against Qt 6, DTK 6 and VLC for audio playback.
