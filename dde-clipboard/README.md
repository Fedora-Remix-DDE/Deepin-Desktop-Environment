# dde-clipboard packaging notes

Upstream: https://github.com/LFRon/dde-clipboard-fix  
Source used by this spec: **personal Fedora fix branch, not direct linuxdeepin upstream**  
Spec: `dde-clipboard.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `LFRon/dde-clipboard-fix`, a personal branch that carries the large
> screenshot clipboard fix for non-blocking Xwayland selection pipes. It is
> not the direct `linuxdeepin/dde-clipboard` repository. The spec pins the
> branch commit until the change is merged upstream.

## Build notes

The package provides the clipboard daemon, history UI, dock plugin and user
service. No local patches are carried; the fork itself is the delta.
