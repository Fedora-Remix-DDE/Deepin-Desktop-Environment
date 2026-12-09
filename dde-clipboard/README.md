# dde-clipboard packaging notes

Upstream: https://github.com/LFRon/dde-clipboard-fix  
Source used by this spec: **personal Fedora fix branch, not direct linuxdeepin upstream**  
Spec: `dde-clipboard.spec` — packaged as
`dde-clipboard 6.1.39-6.20261203git6c11262`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `LFRon/dde-clipboard-fix`, a personal branch that carries the large
> screenshot clipboard fix for non-blocking Xwayland selection pipes. It is
> not the direct `linuxdeepin/dde-clipboard` repository. The spec pins the
> branch commit `6c112622355b7bc5a6a706dac1cecda3eead0a50` (`6c11262`).

## Source delta

The fix serves clipboard writes through a retry loop that waits for
`POLLOUT` on `EAGAIN`, consumes `SIGPIPE` when the requestor aborts, and
returns the stored raw bytes for exact image MIME requests instead of
re-encoding through `QImageWriter`.  Without it, Xwayland screenshot copies
larger than the pipe buffer are truncated and arrive as garbled image data.

The branch is rebased on upstream 6.1.39 and will be dropped once the change
is merged upstream.

## Build notes

The package provides the clipboard daemon, history UI, dock plugin and user
service. No local patches are carried; the fork itself is the delta.
