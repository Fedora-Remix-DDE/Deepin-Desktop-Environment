# Fedora DDE / Deepin RPM specs

This directory contains one RPM spec directory per upstream source repository.
The directory name always matches the upstream Git repository name; the spec
file name follows the Fedora binary/source package name.

## Conventions

- Target: Fedora 45, x86_64 and aarch64, COPR (`mozixun/Fedora-DDE-Remix`).
- 97 source packages in total, plus the dde-desktop comps group, including
  the SeetaFace stack used by `deepin-face`, the OCR engine and the Deepin
  applications.  Runtime packages from Fedora (for example `cryfs`, `fuse`
  and `vlc`) are listed in the comps group instead of being rebuilt here.
- Qt 6 only. DTK 5 (Qt 5) builds are explicitly disabled with `-DDTK5=OFF`.
- Package names follow Fedora where Fedora already has a package
  (`dtk6core`, `dtk6gui`, `dtk6widget`, `dtk6declarative`, `dtk6log`,
  `deepin-terminal`, `deepin-desktop-base`, `deepin-desktop-schemas`).
- New packages follow the upstream project / DDE Debian binary names
  (`dde-*`, `treeland`, `ddm`, `dtk6systemsettings`, ...).
- DTK modules are never merged into one package.  `dtkcore`, `dtkdeclarative`,
  `dtkgui`, `dtkwidget` etc. each have their own directory and spec.
- Keep each `*.patch` next to its spec. When adding, refreshing or dropping
  a `PatchN:` entry, update the [package notes](#patch-index) in the same
  change. Document spec-only adjustments and fork commits separately.
- Sources that are not direct `linuxdeepin` upstream (Fedora Remix forks,
  personal fix branches, pinned snapshots) are called out explicitly in the
  package README.

## Compiler flags

Native C/C++ packages build with Fedora's Clang toolchain and explicit `-O3`,
ThinLTO (`-flto=thin -ffat-lto-objects`) and `ld.lld` (`-fuse-ld=lld`).
Packages that append `-O2`/`-Ofast` or overwrite compiler flags upstream are
overridden in the spec with final CMake release flags so the effective
optimization level stays `-O3`; no extra RPM patches are used for this.
OpenMP packages use the GCC `libgomp` runtime with `-fopenmp=libgomp`.
Go packages remain on the Go toolchain.

## Patch index

**补丁索引：** 下列 36 个包共应用 62 个补丁。每份 README 按 spec 中的 `PatchN`
顺序链接到补丁文件，用中英文说明改动、所解决的问题及适用范围。文件名前缀是历史编号，
例如录屏工具的 `Patch1` 对应 `03-use-system-libs.patch`。增删或刷新补丁时请同步更新说明。

These 36 packages apply 62 patches. Each README links to the patch files
in spec order and explains the change, problem and scope in Chinese and
English. Follow `PatchN` rather than the historical filename prefix.

| 组件 / Area | 包说明 / Package notes |
|---|---|
| 会话与合成器 / Sessions and compositor | [ddm](ddm/README.md), [dde-seatd](dde-seatd/README.md), [treeland](treeland/README.md), [dde-wlroots](dde-wlroots/README.md) |
| 桌面与设置 / Desktop and settings | [dde-shell](dde-shell/README.md), [dde-tray-loader](dde-tray-loader/README.md), [dde-appearance](dde-appearance/README.md), [dde-control-center](dde-control-center/README.md), [dde-network-core](dde-network-core/README.md), [deepin-fcitx5configtool-plugin](deepin-fcitx5configtool-plugin/README.md) |
| 系统服务与配置 / Services and configuration | [dde-api](dde-api/README.md), [dde-daemon](dde-daemon/README.md), [deepin-power-control](deepin-power-control/README.md), [deepin-desktop-schemas](deepin-desktop-schemas/README.md), [deepin-pw-check](deepin-pw-check/README.md) |
| 文件、搜索与压缩 / Files, search and archives | [dde-file-manager](dde-file-manager/README.md), [util-dfm](util-dfm/README.md), [dde-grand-search](dde-grand-search/README.md), [deepin-compressor](deepin-compressor/README.md), [deepin-font-manager](deepin-font-manager/README.md) |
| 工具包与主题 / Toolkits and themes | [deepin-qt6integration](dde-qtintegration/README.md), [dtk6declarative](dtkdeclarative/README.md), [dtk6multimedia](dtkmultimedia/README.md), [gsettings-qt6](gsettings-qt/README.md), [deepin-gtk-theme](deepin-gtk-theme/README.md), [deepin-icon-theme](deepin-icon-theme/README.md) |
| 应用与多媒体 / Applications and media | [deepin-image-viewer](deepin-image-viewer/README.md), [deepin-music](deepin-music/README.md), [deepin-screen-recorder](deepin-screen-recorder/README.md), [deepin-system-monitor](deepin-system-monitor/README.md), [deepin-voice-note](deepin-voice-note/README.md) |
| 文档与图像识别 / Documents and recognition | [deepin-pdfium](deepin-pdfium/README.md), [deepin-ocr-plugin-manager](deepin-ocr-plugin-manager/README.md), [deepin-ocr](deepin-ocr/README.md), [deepin-face](deepin-face/README.md), [seetaface-quality-assessor](seetaface-quality-assessor/README.md) |

另见 [上游问题跟踪](UPSTREAM-ISSUES.md)。[dde-clipboard](dde-clipboard/README.md)、
[dde-services](dde-services/README.md) 和 [xdg-desktop-portal-dde](xdg-desktop-portal-dde/README.md)
的修复已在所用源码分支中，不计入以上 RPM 补丁。

See [upstream issue tracking](UPSTREAM-ISSUES.md) for background. The
clipboard, session services and portal fixes above ship in pinned source
commits and do not count as RPM patches.

## Non-upstream source policy

Most packages consume a `linuxdeepin` tag archive.  The following are
deliberately different and their package README states this explicitly:

| Package | Source used here | Why it is not direct upstream |
|---|---|---|
| `treeland` | `Fedora-Remix-DDE/treeland-enhanced` | Fedora/Treeland integration fork |
| `dde-wlroots` | `Fedora-DDE-Remix/dde-wlroots-enhanced` | Fedora wlroots fork used by Treeland |
| `deepin-power-control` | `Fedora-Remix-DDE/deepin-power-control` commit `92b5168` | fork of upstream `2.0.11` adding the power-profiles-daemon fallback when TLP is inactive |
| `xdg-desktop-portal-dde` | `Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced` | Fedora/Treeland portal fork |
| `dde-clipboard` | `LFRon/dde-clipboard-fix` commit `f213fe0` | personal fix branch for large screenshot payloads, based on upstream `6.2.1` |
| `dde-services` | `Fedora-Remix-DDE/dde-services` branch `fedora-remix/portal-shortcut-stale-id` commit `dac6ab5` | fork of upstream `6.3.3` with the GlobalShortcuts duplicate-trigger fix |
| `dde-shell` | `Fedora-Remix-DDE/dde-shell-enhanced` branch `fix/crash` commit `70b471ed` | fork of upstream `6.3.3` (`c08935e5`) with shared Wayland popup/tooltip lifecycle fixes, tray-popup teardown, taskbar app-menu and layer-shell window-recreation fixes |
| `dde-launchpad` | `Fedora-Remix-DDE/dde-launchpad-enhanced` commit `d9f245e` | fork of upstream `6.3.3` (`778b3b20`) with the fullscreen snapshot paging fix |
| `dde-desktop-comps` | local packaging | comps metadata is not an upstream RPM |
| `openssl-compat`, `deepin-authenticate-compat` | local packaging | Fedora-only OpenSSL 3/4 shims |
| `*-selinux` | local packaging | Fedora SELinux policy modules |

Do not "fix" a fork package by pointing it back at `linuxdeepin` without
checking the package README: the fork carries Fedora-specific integration that
is not in the direct upstream tree.

## Not maintained

`deepin-desktop-base` is deliberately frozen and is **not** updated to newer
upstream release-data tags.  The current 2026.10.28 release describes the
last compatible Deepin 25.3 line; newer tags (for example 2026.12.10) only
change the OS identity to Deepin 27.0.0 and would make `/etc/dde-version`,
`/usr/share/deepin/desktop-version` and the About pages disagree with the
DDE 6.3.3 / 25.3 package set shipped here.  Fedora remains the owner of
`/etc/lsb-release`.

The `dde-desktop` virtual package is not an RPM.  It is provided by the
`dde-desktop-comps` group metadata installed from COPR, and consumed with
`dnf groupinstall dde-desktop` (or `dnf group upgrade dde-desktop`).  There is
no separate `dde-desktop` meta RPM to version or update.

## First DDE build guide

This is the bootstrap order used for Fedora 45 COPR.  It assumes a clean COPR
project with `fedora-45-x86_64` and `fedora-45-aarch64` enabled and no builds.
A package can only start after the `-devel` packages of its build
dependencies are present in the target chroot.

### 0. Prerequisites

On the machine that submits builds:

```bash
sudo dnf install copr-cli rpm-build rpmdevtools   # rpmdevtools provides spectool
sudo dnf copr enable mozixun/Fedora-DDE-Remix
copr-cli whoami
copr-cli get mozixun/Fedora-DDE-Remix
```

The local COPR repository is needed for the `repoquery` publication checks
below; `--forcearch=aarch64` makes DNF query the aarch64 repository.

The COPR project must have both chroots:

```text
fedora-45-x86_64
fedora-45-aarch64
```

### 1. Submit a batch

Build one batch at a time.  The same command works for x86_64 and aarch64:

```bash
copr-cli build mozixun/Fedora-DDE-Remix ./dtkcommon/dtkcommon.spec \
  -r fedora-45-x86_64 -r fedora-45-aarch64 --nowait
```

For iterative work, build a local SRPM and submit it instead.  Generate the
SRPM with the matching `Source`/`Patch` files in `_sourcedir`:

```bash
rpmbuild -bs --define '_sourcedir /path/to/sources' \
  --define '_srcrpmdir /path/to/srpms' ./pkg/pkg.spec
copr-cli build mozixun/Fedora-DDE-Remix /path/to/srpms/pkg-*.src.rpm \
  -r fedora-45-x86_64 -r fedora-45-aarch64 --nowait
```

Do **not** upload the large theme and wallpaper SRPMs.  They all embed the same
387 MB theme tarball (or the 356 MB wallpaper tarball), so submit their
`.spec` files and let COPR fetch `Source0` server-side.

### 2. Wait for repository publication

A COPR build reaching `succeeded` does **not** mean its `-devel` package is
immediately visible.  Pulp publication is asynchronous.  After each batch:

```bash
copr-cli regenerate-repos mozixun/Fedora-DDE-Remix

dnf --forcearch=aarch64 repoquery \
  --repo=copr:copr.fedorainfracloud.org:mozixun:Fedora-DDE-Remix \
  --available dtk6core-devel
```

Only start the next batch when the packages listed in its `BuildRequires` are
available.  Submitting every SRPM at once is the usual cause of
`No match for argument: cmake(Dtk6Core)` and similar failures.

### 3. Batch order

This is the order that was validated for all 97 source packages on Fedora 45
aarch64.  Batches may be parallel internally; do not cross a batch boundary
before publication.

| Batch | Packages | Why this batch |
|---|---|---|
| 0 | `dtkcommon`, `dtk6log`, `treeland-protocols`, `deepin-wayland-protocols`, `gsettings-qt6`, `gio-qt`, `openssl-compat`, `dareader`, `dde-api`, `dde-seatd`, `deepin-power-control`, `dde-daemon`, the SELinux policy packages, `deepin-desktop-base`, `deepin-desktop-schemas`, icon/theme/wallpaper packages, `deepin-pdfium`, `deepin-ocr-plugin-manager`, `seetaface-open-role-zoo`, `seetaface-models`, `dde-desktop-comps` | No DDE build dependencies; data, policy and compatibility shims |
| 1 | `dtk6core`, `dtk6gui`, `dtk6systemsettings`, `deepin-pw-check`, `seetaface-tennis`, `seetaface-authorize` | DTK core stack, PAM/polkit base and SeetaFace bottom layer |
| 2 | `dtk6widget`, `dtk6declarative`, `dde-application-manager`, `deepin-service-manager`, `ddm`, `dde-session`, `util-dfm`, `dde-tray-loader`, `dde-wlroots` | Widget/QML stack, session services and Treeland's build dependency |
| 3 | `dde-shell` first; then `dde-control-center`, `dde-launchpad`, `dde-file-manager`, `dde-grand-search`, `dde-polkit-agent`, `dde-clipboard`; plus `dde-app-services`, `dde-services`, `treeland`, `dde-appearance`, `deepin-music`, `deepin-image-viewer`, `xdg-desktop-portal-dde`, `deepin-screen-recorder` | `dde-shell` must publish `dde-shell-devel` before its consumers; `treeland` needs `dde-wlroots-devel`; `dde-app-services`/`dde-services` can run in parallel with `dde-shell` after batch 2 |
| 4 | `seetaface-boxes`, `seetaface-landmarker`, `seetaface-anti-spoofing-x`, `seetaface-tracker`, `seetaface-recognizer`, `seetaface-pose-estimation`, `seetaface-quality-assessor` | Upper SeetaFace modules; all need `tennis-devel`/`authorize-devel` |
| 5 | `dde-network-core`, `deepin-fcitx5configtool-plugin`, `deepin-font-manager`, `deepin-face` | Cross dependencies on control-center, file-manager and the full SeetaFace stack |
| 6 | Remaining applications (`dde-calendar`, `dde-services`, `deepin-compressor`, `deepin-terminal`, `deepin-editor`, `deepin-draw`, `deepin-reader`, `deepin-scanner`, `deepin-system-monitor`, `deepin-voice-note`, `deepin-qt6integration`, ...) | Can run after batch 2/3 once their DTK and shell dependencies are published |

The critical cases are:

- `dde-launchpad` needs `cmake(DDEShell)`.  Submitting it before
  `dde-shell-devel` is published fails with
  `No match for argument: cmake(DDEShell)`.
- `dde-control-center`, `dde-file-manager`, `dde-grand-search`,
  `dde-polkit-agent` and `dde-clipboard` also need `dde-shell-devel`.
- `dde-network-core` needs both `dde-control-center-devel` and
  `dde-tray-loader-devel`.
- `deepin-font-manager` needs `dde-file-manager-devel`.
- `deepin-face` needs every `seetaface-*-devel`.
- `treeland` needs `dde-wlroots-devel`; build `dde-wlroots` first.

### 4. Install the comps group

`dde-desktop-comps` carries a local comps repository because COPR's Pulp
storage cannot publish group metadata.  Install it before the group:

```bash
sudo dnf copr enable mozixun/Fedora-DDE-Remix
sudo dnf install dde-desktop-comps
sudo dnf groupinstall dde-desktop
```

When rebuilding the group metadata, upload the comps for each chroot:

```bash
copr-cli edit-chroot mozixun/Fedora-DDE-Remix/fedora-45-aarch64 \
  --upload-comps dde-desktop-comps/comps.xml
copr-cli edit-chroot mozixun/Fedora-DDE-Remix/fedora-45-x86_64 \
  --upload-comps dde-desktop-comps/comps.xml
```

### 5. Verify the result

Check that the signed-off architecture has the expected binary packages:

```bash
dnf --forcearch=aarch64 repoquery \
  --repo=copr:copr.fedorainfracloud.org:mozixun:Fedora-DDE-Remix \
  --available dde-shell dde-control-center dde-launchpad dde-file-manager \
  dde-network-core deepin-font-manager deepin-face treeland
```

For a downloaded RPM, verify its payload architecture:

```bash
rpm -qp --qf '%{NAME} %{ARCH}\n' package.rpm
```

### Common failure messages

| Message | Cause / fix |
|---|---|
| `No match for argument: cmake(Dtk6Core)` | `dtk6core-devel` is not published yet; wait for batch 1 and regenerate the repo |
| `No match for argument: cmake(DDEShell)` | `dde-shell-devel` is not published yet; do not submit `dde-launchpad`/control-center/file-manager early |
| `No match for argument: dde-tray-loader-devel` | Build and publish `dde-tray-loader` first |
| `No match for argument: seetaface-boxes-devel` | Build `seetaface-boxes` before `seetaface-tracker` |
| `unrecognized command-line option '-m64'` | The SeetaFace specs remove upstream's x86-only `-m64` under `%ifarch aarch64`; do not drop that block |
| Very slow upload / COPR quota | Submit the theme and wallpaper `.spec` files instead of their SRPMs |

## Build order

The dependency order is:

```text
dtkcommon
dtk6log
dtk6core
treeland-protocols
deepin-wayland-protocols
dtk6gui
dtk6widget
dtk6declarative
dtk6systemsettings
dtk6multimedia
gsettings-qt6
gio-qt
openssl-compat
dareader
deepin-pw-check
deepin-power-control
dde-seatd
dde-daemon
dde-daemon-selinux
ddm
ddm-selinux
dde-desktop-comps
dde-wlroots
treeland
dde-api
dde-api-selinux
dde-session
deepin-service-manager
dde-app-services
dde-services
dde-application-manager
dde-tray-loader
dde-shell
xdg-desktop-portal-dde
dde-launchpad
dde-polkit-agent
dde-appearance
dde-clipboard
udisks2-qt6
deepin-pdfium
deepin-ocr-plugin-manager
util-dfm
dde-file-manager
dde-control-center
dde-grand-search
dde-network-core
mpris-qt6
deepin-music
deepin-fcitx5configtool-plugin
dde-qtintegration (deepin-qt6integration)
deepin-terminal
deepin-editor
dde-calendar
deepin-system-monitor
deepin-system-monitor-selinux
deepin-voice-note
deepin-font-manager
deepin-image-viewer
deepin-draw
deepin-reader
deepin-ocr
deepin-scanner
deepin-compressor
deepin-screen-recorder
deepin-deepinid-client
deepin-account-faces
deepin-desktop-schemas
deepin-icon-theme
deepin-wallpapers
deepin-desktop-theme-common
deepin-desktop-theme-flow
deepin-desktop-theme-bloom
deepin-desktop-theme-vintage
deepin-desktop-theme-hazy-color
deepin-desktop-theme-organic-glass
deepin-desktop-theme-macaron
deepin-desktop-theme-square
deepin-desktop-theme-nirvana
deepin-desktop-theme-origin
deepin-gtk-theme
deepin-sound-theme
deepin-desktop-base
deepin-default-settings
deepin-authenticate-compat
seetaface-open-role-zoo
seetaface-tennis
seetaface-authorize
seetaface-boxes
seetaface-landmarker
seetaface-anti-spoofing-x
seetaface-tracker
seetaface-recognizer
seetaface-pose-estimation
seetaface-quality-assessor
seetaface-models
deepin-face
```

The global theme data is split under `deepin-desktop-themes/`: each package
has its own directory and spec, and `deepin-desktop-theme-nirvana` is the
Deepin 25 default used by the `dde-desktop` group.  `deepin-wallpapers`
provides the static wallpapers referenced by the theme `index.theme` files.

`dde-control-center` build-depends on `deepin-pw-check-devel` and
`dareader-devel` for the accounts/authentication plugins, and on
`dde-shell-devel` for the Treeland integration.  Build those first.

`dde-grand-search` build-depends on `util-dfm-devel` (`dfm6-search`),
`dde-shell-devel`, `dde-tray-loader-devel`, `deepin-service-manager-devel`,
`deepin-pdfium-devel`, Qt6/DTK6, Boost and lucene++.

`dde-network-core` build-depends on `dde-control-center-devel`,
`dde-tray-loader-devel`, KF6NetworkManagerQt, libnm, gsettings-qt6 and Qt6.
The lock-screen plugin is disabled because `dde-session-shell` is not built.

`deepin-screen-recorder` uses qmake6 and builds against the system FFmpeg,
OpenCV, GStreamer, PortAudio, libv4l and DTK6 libraries.

`deepin-music` uses the system VLC, FFmpeg, TagLib, SDL2 and `mpris-qt6`.
`mpris-qt6` is a small qmake6 library packaged before it.

`dde-api` now builds and installs `locale-helper`, adapted for Fedora
(`/etc/locale.conf` and `localedef`). `dde-daemon` provides the
`LangSelector1` session service used by the Language and region page.

`dde-desktop` is a comps virtual package, not an RPM.  The group metadata is
provided by `dde-desktop-comps`, so `dnf groupinstall dde-desktop` installs
the complete DDE Wayland desktop, including DDM, the session, the shell and
the standard applications.  It uses VLC for music, GNOME Logs for journal
viewing and Fedora Media Writer for USB image writing.

COPR's Pulp storage cannot publish comps metadata, so `dde-desktop-comps`
carries a small local comps repository and enables it.  Install the metadata
package first, then the group:

```text
sudo dnf copr enable mozixun/Fedora-DDE-Remix
sudo dnf install dde-desktop-comps
sudo dnf groupinstall dde-desktop
```

The group has no versioned package entries; components such as `dde-shell`
and `dde-tray-loader` can be updated independently.

## Source archives

`SourceN` and `PatchN` can use archive URLs, raw URLs (including pinned
commits) or local filenames. For a local filename, stage the file from the
package directory in `%{_sourcedir}` when building the SRPM. An online
spec URL alone cannot supply those files.

Upstream tarballs come from GitHub/GitLab archives. DTK 6.7.58 has tags
for all modules, including `dtkcore`, `dtkgui` and `dtkwidget`, so those
three specs no longer need the temporary 6.7.56 release-commit pins.

`fcitx5-dde-integration` is intentionally not packaged as an RPM because it
replaces files owned by the Fedora `fcitx5` / `fcitx5-configtool` packages.
Apply it from the ISO kickstart or as a local integration step.

## Known Fedora-specific build workarounds

- `dde-network-core` selects the NetworkManager ABI at build time with the
  existing `-DENABLE_DEEPIN_NMQT=ON/OFF` switch, which defaults to `OFF`.
  Deepin 25's `debian/rules` enables it unconditionally; Fedora builds pass
  `OFF`:
  stock NetworkManager uses the standard `ActivateConnection` API, omits the
  unsupported `flags` option, and masks the Deepin-only Reapply
  `PRESERVE_DHCP` flag.  Deepin builds pass `ON` and keep the private
  `ActivateConnection2` path.  There is no runtime probe, so a fork with the
  same method name but a different signature cannot be misdetected.  The
  session `org.deepin.service.SystemNetwork` service-name mismatch and hook
  path are also corrected.
- The `dde-desktop` group requires `gnome-keyring`, so DDE can reach
  `org.freedesktop.secrets` for agent-owned WiFi/VPN credentials.
- `dde-api` rewrites its installed `DDEAPIConfig.cmake` so it does not add
  `/usr/include` as an explicit `-isystem` path.
- `dde-shell` makes examples optional and removes the redundant `/usr/include`
  from imported OpenGL/X11 targets. The `fix/crash` branch also closes tray
  popups during surface teardown, prevents duplicate quick-panel navigation,
  and reuses shared Wayland popup/menu/tooltip platform windows while hidden.
- `dde-clipboard` tracks the `LFRon/dde-clipboard-fix` `fix/screenshot-copy`
  branch, rebased on upstream 6.2.0, until its fix for large screenshot
  payloads over non-blocking Xwayland selection pipes is merged upstream.
- `deepin-fcitx5configtool-plugin` carries a build patch for Fedora fcitx5
  5.1.23 (C++20, Fcitx5 Utils include and `stringutils.h`) because upstream
  hard-codes C++17 in several subdirectories.
- `deepin-ocr-plugin-manager` and `deepin-image-viewer` build against the
  Fedora `opencv4.pc`/`ncnn` instead of the Debian `opencv_mobile` bundle.
  The OCR manager also drops the ncnn per-extractor Vulkan switch that
  current ncnn releases removed.
- `dtk6multimedia` builds all modules from the `dtkmultimedia` source tree
  (multimedia, OCR and table recognition) against Fedora `opencv4`/`ncnn`,
  FFmpeg 9 and `libmpv.so.2`, splitting out `dtk6ocr`/`dtk6tablerecognizer`
  subpackages. `deepin-ocr` drops its unused `opencv_mobile`/`ncnn`
  pkg-config dependency. Together they provide the local `com.deepin.Ocr`
  service used by screen-recorder and image-viewer.
- `deepin-reader` builds against the system `deepin-pdfium`; the spec
  backports `fileIdentifier()`/`imageObjectRects()` into `deepin-pdfium`
  1.5.8. OFD support is disabled because Fedora has no `rofd-ffi`.
  DOCX conversion uses Fedora's `pandoc-cli`.
- `deepin-scanner` rewrites the hard-coded `/lib/qt6/bin` `lupdate`/`lrelease`
  fallback to `%{_qt6_bindir}`.
- `deepin-system-monitor` uses the shipped translated polkit policy and
  desktop file; Fedora does not ship the Deepin `*-ts-convert` helpers.
- `deepin-voice-note` builds with Qt 6/DTK 6 and VLC; its translation script
  now finds Fedora's `lupdate-qt6`/`lrelease-qt6`, and a missing
  `<QJsonDocument>` include is fixed.
- `deepin-font-manager` now defines the plugin factory IIDs upstream.
  Its remaining patch installs the DFM preview plugin with
  `CMAKE_INSTALL_LIBDIR` so it lands in `/usr/lib64`.

See `UPSTREAM-ISSUES.md` for the corresponding upstream fixes.

## Notes

- `dde-daemon` skips policy regeneration and updates the Go module pin for
  the new Wayland bindings. The spec also installs the upstream tmpfiles
  configuration for wallpaper and avatar caches.
- `dde-daemon` and `dde-services` require `deepin-power-control`
  (`>= 2.0.1` and `>= 2.0.6`, respectively), matching their upstream Debian
  packaging. `deepin-power-control` uses TLP when active and otherwise falls
  back to the standard power-profiles-daemon D-Bus interface. It is also a
  mandatory member of the `dde-desktop` comps group.
- `treeland` bundles waylib but builds against `dde-wlroots-devel`.
  The pixman and PNP ID generator patches belong to `dde-wlroots`.
- OpenSSL 4 removed the legacy SM3/SM4 helper symbols.  `openssl-compat`
  provides provider-backed `EVP_sm3`, `EVP_sm4_cbc` and `EVP_sm4_ecb` with
  `OPENSSL_3.0.0` symbol versions, plus a build-time SM3 header.  `util-dfm` uses a one-line OpenSSL 3/4 API patch; the proprietary
  `deepin-authenticate` binaries use the library.
- `deepin-default-settings` is packaged as a Fedora-safe data subset: skel
  Desktop symlinks and `user-dirs.dirs`.  Distribution-wide files such as
  `/etc/lsb-release`, PAM, sudoers, X11 and sysctl configuration are not
  installed by the RPM.
- `deepin-desktop-base` is intentionally frozen at the last 25.3-compatible
  release data and is not updated to the Deepin 27 tags; Fedora owns
  `/etc/lsb-release`.  See the "Not maintained" section above.
