# xdg-desktop-portal-dde packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `xdg-desktop-portal-dde.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced`, a Fedora/Treeland
> oriented fork of the DDE portal backend. It is not the direct
> `linuxdeepin/xdg-desktop-portal-dde` repository. The fork is pinned by
> commit in the spec.

## Build notes

The package provides the DDE XDG desktop portal backend used by the
`dde-desktop` group. It currently carries no local `.patch` files; the fork is
the delta.
