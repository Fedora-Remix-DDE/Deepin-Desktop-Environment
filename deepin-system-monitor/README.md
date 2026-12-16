# deepin-system-monitor packaging notes

Upstream: https://github.com/linuxdeepin/deepin-system-monitor  
Source used by this spec: direct linuxdeepin upstream (6.5.53)  
Spec: `deepin-system-monitor.spec`

## Patches

### `01-skip-ts-convert.patch`
Fedora does not ship `deepin-policy-ts-convert` or
`deepin-desktop-ts-convert`. The translated policy and desktop files are
already present in the source tree, so the patch removes the regeneration
targets and installs the shipped files as-is.

The former `02-system-monitor-tray-carrier.patch` is no longer needed:
upstream 6.5.53 makes the V3 plugin a pure-card plugin (`Attribute_HasCard`
only), so there is no tray carrier item to rename or hide.

## Build notes

The monitor's system server is also packaged as a separate subpackage and a
SELinux policy package.
