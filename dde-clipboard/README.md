# dde-clipboard packaging notes

Upstream: https://github.com/LFRon/dde-clipboard-fix  
Source used by this spec: **personal Fedora fix branch, not direct linuxdeepin upstream**  
Spec: `dde-clipboard.spec` — packaged as
`dde-clipboard 6.2.1-0.1.20261225gitf213fe0`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `LFRon/dde-clipboard-fix`, a personal branch that carries the large
> screenshot clipboard fix for non-blocking Xwayland selection pipes. It is
> not the direct `linuxdeepin/dde-clipboard` repository. The spec pins the
> branch commit `f213fe0020b514ae9719faf378ff043004a3bcc8` (`f213fe0`).

## 源码分支修复 / Source delta

修复来自基于上游 6.2.1 的 [`f213fe0`](https://github.com/LFRon/dde-clipboard-fix/commit/f213fe0020b514ae9719faf378ff043004a3bcc8)，
spec 没有另加补丁。XWayland 的非阻塞管道一次可能写不完整张截图。分支在短写后继续传输，
遇到 `EAGAIN` 时等待管道可写，接收端退出时处理 `SIGPIPE`。请求的图片 MIME 类型完全匹配时
直接返回原始字节，避免大截图被截断或重复编码后粘贴异常。

The fix serves clipboard writes through a retry loop that waits for
`POLLOUT` on `EAGAIN`, consumes `SIGPIPE` when the requestor aborts, and
returns the stored raw bytes for exact image MIME requests instead of
re-encoding through `QImageWriter`.  Without it, Xwayland screenshot copies
larger than the pipe buffer are truncated and arrive as garbled image data.

The branch is rebased on upstream 6.2.1 and will be dropped once the change
is merged upstream.

## Build notes

The package provides the clipboard daemon, history UI, dock plugin and user
service. No local patches are carried; the fork itself is the delta.
