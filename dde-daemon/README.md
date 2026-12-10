# dde-daemon packaging notes

Upstream: https://github.com/linuxdeepin/dde-daemon  
Source used by this spec: direct linuxdeepin upstream (6.3.0)  
Spec: `dde-daemon.spec`

## Patches

### `01-skip-policy-regeneration.patch`
Fedora does not provide `deepin-policy-ts-convert`. The translated polkit
policy files are already present in `misc/ts` and `misc/polkit-action`, so the
patch removes `ts_to_policy` from the Makefile build target and lets the spec
install the shipped policies. This avoids a build-time dependency on a
Deepin-only translation helper.

### `02-dde-api-6.3-wayland.patch`
6.3.0 adds the Treeland keyboard-layout helper, which imports the new
`github.com/linuxdeepin/dde-api/wayland` packages.  The upstream `go.mod`
still pins a 2026-05-11 dde-api snapshot from before those packages existed;
Deepin's Debian build uses `GO111MODULE=off` plus a system `dde-api-dev`, so
it does not hit the stale pin.  The patch points the module at the dde-api
6.3.0 tag commit (`f37d43e22828`) and updates the two `go.sum` lines.

## Build notes

The daemon itself is built unmodified. The spec only removes
Fedora-incompatible GRUB and LightDM data from the buildroot, and relies on
the upstream Makefile's `/usr/libexec/deepin` layout.  Note that 6.3.0
also ships the generated `treeland-input-manager` protocol file, so the
`generate-treeland-input-manager` Makefile target is not needed for the
build.
