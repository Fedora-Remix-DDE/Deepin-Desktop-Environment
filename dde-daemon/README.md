# dde-daemon packaging notes

Upstream: https://github.com/linuxdeepin/dde-daemon  
Source used by this spec: direct linuxdeepin upstream (6.2.2)  
Spec: `dde-daemon.spec`

## Patches

### `01-skip-policy-regeneration.patch`
Fedora does not provide `deepin-policy-ts-convert`. The translated polkit
policy files are already present in `misc/ts` and `misc/polkit-action`, so the
patch removes `ts_to_policy` from the Makefile build target and lets the spec
install the shipped policies. This avoids a build-time dependency on a
Deepin-only translation helper.

## Build notes

The daemon itself is built unmodified. The spec only removes
Fedora-incompatible GRUB and LightDM data from the buildroot, and relies on
the upstream Makefile's `/usr/libexec/deepin` layout.
