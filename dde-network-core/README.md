# dde-network-core packaging notes

Upstream: https://github.com/linuxdeepin/dde-network-core  
Source used by this spec: direct linuxdeepin upstream (6.2.2)  
Spec: `dde-network-core.spec`

## Patches

### `01-skip-dss-plugin.patch`
The DSS (lock screen) network plugin is only useful with `dde-session-shell`,
which Fedora does not build. The patch makes the subdirectory optional
(`BUILD_DSS_PLUGIN`, default ON for upstream) and the spec passes `OFF`, so
the package does not fail on a missing lock-screen dependency.

### `02-nm-api-compat.patch`
Deepin's NetworkManagerQt fork adds a private `addAndActivateConnection2`
API. Fedora uses stock NetworkManagerQt, which does not have it. The patch
adds the `ENABLE_DEEPIN_NMQT` build switch (default OFF), routes the call
through a compatibility helper on Fedora and keeps the Deepin path available
to Deepin's own Debian packaging. This is a build-time ABI switch, not a
runtime probe.

## Build notes

The spec builds with `-DENABLE_DEEPIN_NMQT=OFF` and without the DSS plugin.
The dock network plugin and the secret dialog are installed normally.
