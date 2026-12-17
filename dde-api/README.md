# dde-api packaging notes

- Upstream: https://github.com/linuxdeepin/dde-api
- Source used by this spec: direct linuxdeepin upstream (6.3.1)
- Spec: `dde-api.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-locale-helper.patch`](01-fedora-locale-helper.patch)

Fedora 没有 Debian 的 `/etc/locale.gen` 和 `locale-gen`，控制中心因而无法切换系统语言。
补丁让语言助手检查 glibc 的语言源文件和字符映射，调用 `localedef --no-archive` 生成区域数据，
并只替换 `/etc/locale.conf` 中的 `LANG`，保留其他变量。服务的 `ReadWritePaths`
也随之改为 `/etc/locale.conf` 和 `/usr/lib/locale`。

Fedora lacks Debian's `/etc/locale.gen` and `locale-gen`, so the control
center could not switch the system language. The helper now checks glibc
locale sources and charmaps, runs `localedef --no-archive`, and replaces
only `LANG` in `/etc/locale.conf`. The service's `ReadWritePaths` now cover
that file and `/usr/lib/locale`.

## Build notes

The spec also removes the explicit `/usr/include` from the installed
`DDEAPIConfig.cmake` so consumers can use GCC's normal header search order.

### Locale helper activation

Fedora ships `99-default-disable.preset`, so a unit is disabled unless the
owning package provides a preset.  `dde-api` installs
`90-dde-api.preset` to enable `deepin-locale-helper.service`; enabling the
unit also creates the `dbus-org.deepin.dde.LocaleHelper1.service` alias that
the D-Bus system service file references.  `%post` reapplies the preset on
upgrades because `%systemd_post` only handles the first installation.
Without this, `LangSelector1` cannot activate `LocaleHelper1` and language
switching fails before `localedef` runs.
