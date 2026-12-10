# dde-wlroots packaging notes

Upstream: https://github.com/Fedora-DDE-Remix/dde-wlroots-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `dde-wlroots.spec`

> **Not direct upstream / 非直接上游.** This package consumes
> `Fedora-DDE-Remix/dde-wlroots-enhanced`, a Fedora-oriented fork of the
> wlroots tree used by Treeland. It is not the `linuxdeepin/dde-wlroots`
> repository. The fork carries the Fedora compatibility changes below and is
> pinned by commit in the spec.

Pinned commit: `8cb7f1e7a0456466e0b99bb667413f044605f783` (`8cb7f1e`),
packaged as `dde-wlroots 0.20.2-8.20261210git8cb7f1e`.

## Fork delta

Besides the two build patches below, the fork carries the renderer work
Treeland needs:

- Vulkan render buffer acquire/ownership fixes (UNDEFINED first acquire,
  GENERAL first DMA-BUF readback, skip FOREIGN for own render buffers);
- optional sampleable render buffers and the Qt Quick texture-sync bridge;
- clearing the two-pass blend image on first use;
- XWayland XEmbed focus handling and the association/map race fix;
- restoring stock pointer-grab replacement during drags (the popup-grab
  priority experiment was dropped in release 5 because it broke popup-based
  drop targets);
- rebased onto `linuxdeepin/dde-wlroots` master 79eac1c, including
  `_NET_WM_STATE` clearing and the ext-image-copy-capture/screencopy
  pause/resume work.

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
