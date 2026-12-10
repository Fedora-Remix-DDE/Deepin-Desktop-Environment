# dde-network-core packaging notes

Upstream: https://github.com/linuxdeepin/dde-network-core  
Source used by this spec: direct linuxdeepin upstream (6.3.0)  
Spec: `dde-network-core.spec`

## Patches

### `01-skip-dss-plugin.patch`
The DSS (lock screen) network plugin is only useful with `dde-session-shell`,
which Fedora does not build. The patch makes the subdirectory optional
(`BUILD_DSS_PLUGIN`, default ON for upstream) and the spec passes `OFF`, so
the package does not fail on a missing lock-screen dependency.

## Build notes

Upstream 6.3.0 merged the stock-NetworkManager compatibility work: the
`ENABLE_DEEPIN_NMQT` build switch and the `addAndActivateConnection2Compat` /
`compatReapplyFlags` helpers are now in the upstream tree, so the old
`02-nm-api-compat.patch` is gone.  The Fedora spec still passes
`-DENABLE_DEEPIN_NMQT=OFF` and keeps the optional DSS plugin disabled.
The dock network plugin and the secret dialog are installed normally.
