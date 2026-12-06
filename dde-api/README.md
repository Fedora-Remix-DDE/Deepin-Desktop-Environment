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
