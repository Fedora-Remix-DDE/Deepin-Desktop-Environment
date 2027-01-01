# deepin-terminal packaging notes

Upstream: https://github.com/linuxdeepin/deepin-terminal  
Source used by this spec: `Fedora-Remix-DDE/deepin-terminal` branch
`fix/terminalwidget`, based on upstream tag `6.6.0` (`4753ef4`) and pinned at
`f63de8e0`; **Version stays `6.6.0` (Release 4)** because this is a set of
bug fixes/backports on the 6.6.0 source, not a new upstream release.  
Spec: `deepin-terminal.spec`

## 版本与源码基线 / Version and source baseline

上游 `master` 仍是 6.5.44（旧 3rdparty qtermwidget），而 6.6.0 实际位于
tag `6.6.0`（`develop/terminalwidget` 分支）。本包的 `Source0` 已从上游
tarball 切换到 fork 的 `fix/terminalwidget` 分支，该分支直接基于 tag
`6.6.0`，按单一职责整理为 26 个修复/特性提交；`Version` 仍保持
`6.6.0`，仅将 `Release` 提升到 `4`。如需回退，可回退到上一版
6.6.0-3（pin `6ca79808`），或把 `Source0` / `%prep` 恢复为 6.6.0-1
的上游 tarball（`%{url}/archive/%{version}/...`、`-n
deepin-terminal-%{version}`）并将 `Release` 改回 `1`，或删除 fork
分支；旧版本 RPM 仍可从 COPR 历史构建取回。

Upstream `master` is still 6.5.44 (the old 3rdparty qtermwidget), while
6.6.0 lives on tag `6.6.0` (`develop/terminalwidget`). `Source0` now points
to fork branch `fix/terminalwidget`, based directly on tag `6.6.0` and split
into 26 focused fix/feature commits. The package **stays at Version 6.6.0**
with Release bumped to 4; no upstream version bump is implied. To roll back,
use the previous 6.6.0-3 pin `6ca79808`, or restore the 6.6.0-1 upstream
tarball Source0/`%prep` and Release 1, or remove the fork branch; previous
RPMs remain available in COPR history.

## Fork 改动 / Fork delta (`fix/terminalwidget`, `f63de8e0`)

- `fix(terminalwidget): clear process cache when PTY exits`：PTY 退出时
  清空残留 PID 缓存，修复 `exit` 后误弹关闭确认。
- `fix(terminalwidget): export COLORTERM=truecolor to child processes`：
  子进程导出 `COLORTERM=truecolor`。
- `fix(terminalwidget): map 256-color indices 8-15 to intense palette`：
  修正 256 色索引 8-15 错位到 `Color5Intense=#1E90FF` 的问题。
- `fix(terminalwidget): terminate OSC 52 on ST and bound its state`：
  OSC 52 支持 ST 结束、CAN/SUB、跨 chunk 与 64MB 上限，修复复制后假死。
- `fix(terminalwidget): wire bracketed paste mode to the view`：接通
  `?2004` 括号粘贴（bash 5.3/Readline 默认启用）。
- `fix(terminalwidget): wire focus reporting to the parser`：接通
  `?1004` 焦点上报并移除伪造焦点事件。
- `fix(terminalwidget): report mouse hover drag and all button releases`：
  修正鼠标模式极性/接线，补齐 hover/drag/SGR 释放编码。
- `feat(terminalwidget): support OSC 22 mouse pointer shapes`：支持
  OSC 22 指针形状并避免每帧强制 I-Beam。
- `fix(terminalwidget): repaint cursor after DECSCUSR changes`：光标形状
  切换立即重绘。
- `fix(terminalwidget): absorb DCS/APC/PM/SOS string sequences`：吸收
  DCS/APC/PM/SOS，避免 XTGETTCAP/Kitty 探测等载荷漏到屏幕。
- `fix(build): restore version extraction from debian/changelog`：恢复
  `VERSION=6.6.0` 提取，应用与 XTVERSION 可报告正确版本。
- `feat(terminalwidget): answer XTVERSION/XTGETTCAP and modernize DA replies`：
  恢复 DA1/DA2 与 XTVERSION (`CSI > q`)、XTGETTCAP Ms/RGB/Tc 应答。
- `feat(terminalwidget): answer OSC 4/10/11/12 color queries`：按当前
  配色回复前景/背景/光标色与 256 色调色板查询。
- `feat(terminalwidget): report cell and window pixel sizes`：
  `TIOCSWINSZ` 填入像素尺寸并实现 `CSI 14 t` / `CSI 16 t`。
- `feat(terminalwidget): handle synchronized output and color scheme modes`：
  处理 `?2026` / `?2031`、DECRQM 查询、`CSI ?996n`/`CSI ?997;1/2n`
  颜色方案上报及 Kitty 键盘查询 `CSI ?u` -> `?0u`。

### 第二轮补充 (6.6.0-3 `6ca79808` / 6.6.0-4 `f63de8e0`)

- `fix(terminalwidget): update input method cursor rect and IME queries`：
  主动上报 Qt `QInputMethod::update(ImCursorRectangle)`、鼠标释放
  `inputMethod()->show()`、补全 `inputMethodQuery`，修复 fcitx5 在
  OpenCode 等全屏 TUI 下候选窗乱飘。
- `feat(terminalwidget): defer frame updates during synchronized output`：
  `?2026h/l` 真正暂存整帧到 `?2026l`（200ms 兜底超时）。
- `feat(terminalwidget): add OSC 7/133 shell integration for bash`：
  解析 OSC 7/133/633/3008，并通过继承 `PROMPT_COMMAND`/`PS0` 为 bash
  注入 OSC 133;D/A/B/C、OSC 7 与默认标题，保留已有环境变量。
- `feat(terminalwidget): support clickable OSC 8 hyperlinks`：
  解析 OSC 8，绘制下划线、Ctrl 悬停手型、点击打开并通过
  `urlTriggered` 透传。
- `feat(terminalwidget): support Kitty/Sixel/iTerm2 terminal images`：
  新增屏幕图片层与视图绘制；Kitty graphics（查询/分块/直接 RGB、
  RGBA、PNG/文件/缓存/放置/删除）、Sixel 解码、OSC 1337 内联图片。
- `feat(terminalwidget): support Kitty keyboard and modifyOtherKeys`：
  支持 `CSI > flags u` 栈、`CSI ? u` 查询、Kitty 键码/修饰/事件编码、
  `CSI > 4;level m` modifyOtherKeys。
- `feat(terminalwidget): apply OSC 4/10/11/12 color changes and resets`：
  运行期设置/重置调色板、默认前景/背景/光标色（不写回主题配置）。
- `feat(terminalwidget): support OSC 52 clipboard read queries`：
  受 `allow_osc52` 保护的剪贴板读取与 OSC 52 回复通路。
- `feat(terminalwidget): encode mouse modifiers and initial focus report`：
  鼠标上报修饰键 +4/+8/+16，`?1004h` 已聚焦时补发 `ESC[I`。
- `fix(terminalwidget): correct shell cwd, Kitty chunking and sync queueing`
  及 `fix(terminalwidget): fix bash OSC 133 prompt suffix and keep title`：
  修复 OSC 7 主机大小写/路径、无 id Kitty 续块、`?2026h` 挂起帧、bash
  标题回归，以及 `PS1` 末尾 OSC 133;B 转义导致提示符多出字面 `]`。

这些改动针对 OpenCode/OpenTUI 等现代 TUI 与 bash 5.3 所需的终端协议，
同时保留原有安全策略（OSC 52 写入仍受“Allow OSC52 clipboard access”
设置控制）。

These are terminal-protocol fixes for modern TUIs such as OpenCode/OpenTUI
and bash 5.3; the existing OSC 52 clipboard permission setting is preserved.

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
