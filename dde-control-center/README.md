# dde-control-center packaging notes

Upstream: https://github.com/linuxdeepin/dde-control-center  
Source used by this spec: direct linuxdeepin upstream (6.3.0)  
Spec: `dde-control-center.spec`

## Patches

### `01-fedora-branding.patch`
DTK only knows the Deepin/UOS product identity. On Fedora the system
information page would otherwise show an empty or Deepin-specific product
name. The patch recognises `DSysInfo::Fedora`, uses the distribution name and
version from `/etc/os-release`, and displays the Fedora Remix DDE logo from
`/usr/share/dde-control-center/logo/`. It is a product-identity change, not a
behavioural change to the control center.

### `02-skip-ts-convert.patch`
Fedora does not ship `deepin-desktop-ts-convert`. The translated desktop file
is already present in the source tree, so the build installs it as-is instead
of regenerating it. This is a build-only Fedora adaptation.

## Build notes

The spec builds the control center against Fedora's Qt 6, DTK 6,
`deepin-pw-check-devel` and `dareader-devel`. The accounts/authentication
plugins are part of the normal Fedora build.

6.3.0 adds a separate settings data service.  The package now also installs
`dde-control-center-settings` (wrapper in `/usr/bin`, binary in
`/usr/libexec/deepin`), the `org.deepin.dde.ControlCenter.Settings1` D-Bus
service and `org.deepin.dde.control-center-settings.service`.  The new
service uses `Qt6::Qml`; the existing `cmake(Qt6Qml)` and
`cmake(Qt6QmlModelsPrivate)` build requirements already provide it.
