# deepin-voice-note packaging notes

Upstream: https://github.com/linuxdeepin/deepin-voice-note  
Source used by this spec: direct linuxdeepin upstream (6.6.10)  
Spec: `deepin-voice-note.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-build-fixes.patch`](01-fedora-build-fixes.patch)

语音转文字模块显式包含 `<QJsonDocument>`，修复 Qt 6.11 起不再通过 `QJsonParseError`
间接引入该类型导致的编译错误。翻译脚本允许指定工具路径，默认优先查找 Fedora 的
`lupdate-qt6` 和 `lrelease-qt6`，再回退到无版本后缀的命令，避免找不到翻译工具。

The speech-to-text module now includes `<QJsonDocument>` directly because
Qt 6.11 stopped including it through `QJsonParseError`. The translation
script accepts `LUPDATE_BIN` and `LRELEASE_BIN` overrides, otherwise
preferring Fedora's `lupdate-qt6` and `lrelease-qt6` before trying the
unversioned names.

## Build notes

The application builds against Qt 6, DTK 6 and VLC for audio playback.
