# deepin-system-monitor packaging notes

Upstream: https://github.com/linuxdeepin/deepin-system-monitor  
Source used by this spec: direct linuxdeepin upstream (6.5.51)  
Spec: `deepin-system-monitor.spec`

## Patches

### `01-skip-ts-convert.patch`
Fedora does not ship `deepin-policy-ts-convert` or
`deepin-desktop-ts-convert`. The translated policy and desktop files are
already present in the source tree, so the patch removes the regeneration
targets and installs the shipped files as-is.

### `02-system-monitor-tray-carrier.patch`
The V3 plugin's 24px tray carrier used the same item key as the legacy V2
plugin, so the dock could not hide the carrier independently. The patch gives
it the dedicated `system-monitor-tray-carrier` key and marks it
`Attribute_CanSetting`, letting the dock hide it while the
`system-monitor-card` surface remains visible.

## Build notes

The monitor's system server is also packaged as a separate subpackage and a
SELinux policy package.
