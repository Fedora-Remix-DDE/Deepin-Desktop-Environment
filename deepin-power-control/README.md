# deepin-power-control packaging notes

Upstream: https://github.com/linuxdeepin/deepin-power-control  
Source used by this spec: **Fedora Remix fork**, commit `92b5168`  
Fork: https://github.com/Fedora-Remix-DDE/deepin-power-control  
Spec: `deepin-power-control.spec` — packaged as `deepin-power-control 2.0.11`

## Source delta

The fork commit `92b5168` is based on upstream 2.0.11 (`ded47e96`) and adds
the power-profiles-daemon fallback (upstream PR #4):

- Each process detects once whether TLP is installed and `tlp.service` is
  active.
- If so, the existing TLP configuration and rule path is kept unchanged.
- Otherwise, DDE modes switch the standard FreeDesktop
  `org.freedesktop.UPower.PowerProfiles` `ActiveProfile` over the system bus
  (with legacy `net.hadess.PowerProfiles` compatibility), without reading or
  modifying tuned configuration.
- `saving` and `lowbat` map to `power-saver`, while `performance` and
  `balance` map to `performance` and `balanced`. TLP-only `--dev-idle` is
  ignored in fallback mode.

## Build notes

The package is built with the Go toolchain and Fedora's Go module handling,
without Clang/C++ flags. The binary installs to `%{_bindir}`; Fedora's
`/usr/sbin -> bin` symlink keeps the upstream `/usr/sbin/deepin-power-control`
path working. The spec intentionally does not require or recommend `tlp`,
because Fedora's `tlp` conflicts with the default `tuned` stack; the fallback
works with `tuned-ppd` or any other compatible Power Profiles service.
`dde-daemon` and `dde-services` carry the runtime dependency on this package,
matching their upstream Debian packaging.
