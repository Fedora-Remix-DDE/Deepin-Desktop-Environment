# dde-wlroots packaging notes

Upstream: https://github.com/Fedora-DDE-Remix/dde-wlroots-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `dde-wlroots.spec`

> **Not direct upstream / 非直接上游.** This package consumes
> `Fedora-DDE-Remix/dde-wlroots-enhanced`, a Fedora-oriented fork of the
> wlroots tree used by Treeland. It is not the `linuxdeepin/dde-wlroots`
> repository. The fork carries the Fedora compatibility changes below and is
> pinned by commit in the spec.

## Patches

### `01-relax-pixman.patch`
wlroots 0.20.2 requires `pixman-1 >= 0.46.4`, but Fedora 45 ships 0.46.2.
The DRM backend only uses APIs that are already present in 0.46.2, so the
patch relaxes the pkg-config check to 0.46.2.

### `02-pnpids-no-heredoc.patch`
`gen_pnpids.sh` generated C code through a here-document whose command
substitution shared stdin with the here-document. Under the RPM build shell
the generated text was consumed twice and `cat` failed. The patch emits the
same source with `printf`, making the generator deterministic in mock.

## Build notes

This is a build-time dependency of Treeland. It installs only headers and the
static library needed by Treeland; it is not a runtime desktop component.
