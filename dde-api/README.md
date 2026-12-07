# dde-api packaging notes

Upstream: https://github.com/linuxdeepin/dde-api  
Source used by this spec: direct linuxdeepin upstream (6.2.2)  
Spec: `dde-api.spec`

## Patches

### `01-fedora-locale-helper.patch`
Fedora stores the system locale in `/etc/locale.conf`, not Debian's
`/etc/default/locale`. The patch rewrites the locale helper to update `LANG=`
in `/etc/locale.conf` while preserving other variables, and to generate
locales with Fedora's `localedef` layout. Without it the Language and Region
page writes a Debian-only file and cannot switch the system locale.

## Build notes

The helper is small; the patch is the only DDE source change. The spec keeps
the Fedora service name and install path.

### Locale helper activation

Fedora ships `99-default-disable.preset`, so a unit is disabled unless the
owning package provides a preset.  `dde-api` installs
`90-dde-api.preset` to enable `deepin-locale-helper.service`; enabling the
unit also creates the `dbus-org.deepin.dde.LocaleHelper1.service` alias that
the D-Bus system service file references.  `%post` reapplies the preset on
upgrades because `%systemd_post` only handles the first installation.
Without this, `LangSelector1` cannot activate `LocaleHelper1` and language
switching fails before `localedef` runs.
