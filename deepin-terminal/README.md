# deepin-terminal packaging notes

Upstream: https://github.com/linuxdeepin/deepin-terminal  
Source used by this spec: direct linuxdeepin upstream (6.6.0)  
Spec: `deepin-terminal.spec`

## 补丁说明 / Patches

### Patch0: [`01-chardet-detect-r-length.patch`](01-chardet-detect-r-length.patch)

Fedora 的 `libchardet` 在 `CHARDET_BINARY_SAFE` 下声明
`detect_r(const char *, size_t, DetectObj **)`，需要显式长度参数；
6.6.0 的新终端编码检测器仍按两参数调用，导致 Clang 编译失败。补丁把
`detectTextCoding()` 中的调用改为传入 `strlen(data)`。

Fedora's `libchardet` declares `detect_r(const char *, size_t, DetectObj **)`
when `CHARDET_BINARY_SAFE` is enabled, while deepin-terminal 6.6.0 calls it
with two arguments. Pass `strlen(data)` so the new encoding detector builds
on Fedora.

## Build notes

6.6.0 integrates the self-developed terminal widget directly into the main
binary and removes the 3rdparty terminalwidget library install; the spec's
old prep sed and install cleanup commands were dropped accordingly.
