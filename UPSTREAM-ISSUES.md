# Upstream issues found while packaging DDE for Fedora 45

这里记录上游问题、Fedora 适配和已移除补丁的背景。要查当前构建实际应用的补丁及其中英文用途，
请看[补丁索引](README.md#patch-index)。

This file tracks build and runtime issues, including fixes since adopted
upstream. See the [patch index](README.md#patch-index) for the patches
currently applied by each spec and their bilingual rationale.

## Source fork tracking

The packaging now follows these maintained forks:

- `dde-wlroots`: `https://github.com/Fedora-DDE-Remix/dde-wlroots-enhanced.git`,
  branch `master`.
- `treeland`: `https://github.com/Fedora-Remix-DDE/treeland-enhanced.git`,
  branch `master`.
- `xdg-desktop-portal-dde`:
  `https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced.git`,
  branch `master`, pinned at `9deff60`.
- `dde-services`: `https://github.com/Fedora-Remix-DDE/dde-services.git`,
  branch `fedora-remix/portal-shortcut-stale-id`, based on the upstream
  `6.3.3` tag (`e3b3ccc`) and pinned at `dac6ab5`.
- `dde-shell`: `https://github.com/Fedora-Remix-DDE/dde-shell.git`,
  branch `fix/crash`, based on upstream tag `6.3.3` (`c08935e5`) and
  pinned at `c99ca96a` for the tray-popup teardown and taskbar app-menu
  fixes.
- `dde-launchpad`: `https://github.com/Fedora-Remix-DDE/dde-launchpad-enhanced.git`,
  branch `master`, based on upstream `6.3.3` (`778b3b20`) and pinned at
  `d9f245e` for the fullscreen snapshot paging fix.
- `deepin-power-control`: `https://github.com/Fedora-Remix-DDE/deepin-power-control.git`,
  branch `feat/power-profiles-daemon-fallback`, rebased on upstream
  `2.0.11` (`ded47e96`) and pinned at `92b5168` for the
  power-profiles-daemon fallback.
- `dde-clipboard`: `https://github.com/LFRon/dde-clipboard-fix.git`, branch
  `fix/screenshot-copy`, rebased on upstream `6.2.1` and pinned at commit
  `f213fe0020b514ae9719faf378ff043004a3bcc8`.

`xdg-desktop-portal-dde` is the DDE backend for the distro-provided
`xdg-desktop-portal` and is a mandatory package in the `dde-desktop` group.

### dde-services source pin

`dde-services` is pinned to the Fedora Remix branch
`fedora-remix/portal-shortcut-stale-id`, now rebased onto the upstream
`6.3.3` tag (`e3b3ccc`).  Upstream 6.3.3 ports the brightness keys and
power-saving brightness control to `treeland_output_manager_v2`, and does
not include the duplicate-trigger Bind fix.  The single fork commit
`dac6ab5` keeps that fix on top of the release.  The package uses the
pre-release version `6.3.3-0.1.20261230gitdac6ab5` so the next upstream
version that includes the fix naturally supersedes it.

## xdg-desktop-portal-dde / GlobalShortcuts ListShortcuts

- `GlobalShortcutsController::ListShortcuts` returned every store record with
  `enabled=true`, including records whose live session reference was already
  gone (`active=false`).
- Chromium/Electron clients call `ListShortcuts` before `BindShortcuts` and
  treat a returned ID as already registered.  After a logout/relogin the
  persistent record made them skip `BindShortcuts`, so the shortcut stayed
  unbound for the new session while the application still reported success.
- Suggested upstream fix: only expose shortcuts that are active in a live
  session; the persistent store is for remembering triggers, not for claiming
  that a session already bound them.
- Local source: the [portal fork](xdg-desktop-portal-dde/README.md) at
  `9deff60` filters inactive records and includes the regression test
  `listBeforeBindOmitsInactiveHistory()`.

## dde-services / GlobalShortcuts duplicate triggers in one Bind request

- `PortalShortcutManager::commitSessionBindings()` rejected the whole request
  with `Keybinding1.Error.Conflict` when two shortcut IDs in the same Bind
  request used the same trigger.  Electron derives the ID from a per-profile
  UUID, so a profile change sends the stale ID and the new ID with the same
  trigger in one request, and nothing gets bound.
- Suggested upstream fix: resolve conflicts per shortcut instead of per
  request: prefer the ID declared by the current Bind when the historical ID
  has no live session, persist the stale record as disabled, and leave a
  trigger owned by another live session untouched.
- Local source: `Fedora-Remix-DDE/dde-services` commit `dac6ab5`, based on
  upstream `6.3.3` (PR #242).

## dde-clipboard / Xwayland screenshot copy

- `WlrDataControlClipboardInterface::onSourceSend()` served the selected data
  with a single `QFile::write()`.  The requestor owns the pipe,
  and Xwayland creates non-blocking pipe ends for selection transfers.  A
  screenshot larger than the pipe buffer is therefore truncated at `EAGAIN`
  and reaches the client as incomplete, garbled image data.
- Suggested upstream fix: retry short writes and wait for `POLLOUT` on
  `EAGAIN`, consume `SIGPIPE` on a requestor abort, and serve the stored raw
  bytes for exact image MIME requests instead of re-encoding through
  `QImageWriter`.
- Local packaging: the `LFRon/dde-clipboard-fix` `fix/screenshot-copy` branch
  carries the fix.  The source is pinned to commit
  `ebb8ed3571a4f25b6e8361089e2fff1084d77ce1`, rebased on upstream 6.2.0,
  until the change is merged upstream.

## deepin-fcitx5configtool-plugin

- `src/CMakeLists.txt` and its subdirectories hard-code
  `CMAKE_CXX_STANDARD 17` and `CMAKE_CXX_FLAGS "-g -Wall"`.  The subdirectories
  override flags supplied by the caller.
- Fedora fcitx5 5.1.23 requires C++20 and needs the
  `Fcitx5/Utils` include directory plus `fcitx-utils/stringutils.h`.
- Suggested upstream fix: make the required C++ standard a cache option and
  add `Fcitx5::Utils` to the targets that include fcitx headers, instead of
  overriding `CMAKE_CXX_FLAGS` in subdirectories.
- Local workaround: `01-fedora-cxx20.patch` selects C++20 for the plugin
  and helper, preserves Fedora's `CMAKE_CXX_FLAGS` and adds the Fcitx5
  Utils include directory plus the `stringutils.h` forced include.

## dde-api / DDEAPI CMake package

- `cmake/DDEAPI/DDEAPIConfig.cmake` sets
  `DDE_API_INCLUDE_DIRS "/usr/include"`.
- CMake turns that into `-isystem /usr/include` for every consumer.  GCC then
  treats `/usr/include` as an explicit system directory; libstdc++'s
  `#include_next <stdlib.h>` skips it and compilation fails with
  `stdlib.h: No such file or directory`.
- Suggested upstream fix: do not add `/usr/include` (it is a default include
  path), or use `${PACKAGE_PREFIX_DIR}/include` only for non-default prefixes.
- Local fix: the `dde-api` spec rewrites the installed
  `DDEAPIConfig.cmake` to use an empty include list.

## dde-network-core / NetworkManager D-Bus extensions

- `net-view/operation/private/netwirelessconnect.cpp` and
  `netmanagerthreadprivate.cpp` pass a `flags` option to
  `AddAndActivateConnection2` and use the `ActivateConnection2` method.
  Both are extensions from Deepin's NetworkManager fork
  (`uniontech002_add_activeconnection_flags.patch`); stock NetworkManager
  rejects the unknown `flags` option with `Unknown extra option passed` and
  has no `ActivateConnection2` method.
- The frontend ignored the D-Bus reply error in the new-connection path, so
  clicking a Wi-Fi network silently did nothing on Fedora.
- Suggested upstream fix: use the existing `ENABLE_DEEPIN_NMQT=ON/OFF`
  build-time switch instead of assuming Deepin's private extensions are
  always present.  A runtime introspection check still cannot detect a fork
  that keeps the same method name but changes the argument signature, so it
  is not a complete ABI guarantee.
- Fixed upstream in 6.3.0: the `ENABLE_DEEPIN_NMQT` switch and the
  `addAndActivateConnection2Compat`/`compatReapplyFlags` helpers are now in
  the upstream tree.  Fedora builds pass `OFF`, which filters unsupported
  options, uses the standard activation methods, masks the private Reapply
  flag, and logs activation errors instead of dropping them.  Deepin builds
  keep `ON` and the private `ActivateConnection2` path unchanged.  The
  former `02-nm-api-compat.patch` is no longer shipped.
- `network-service-plugin/src/system/nmaccess.cpp` passes
  `reapplyFlags` (DConfig default 2) to `Device.Reapply`.  Value 2 is the
  Deepin-only `PRESERVE_DHCP` extension; stock NetworkManager only accepts
  `NONE` (0) and `PRESERVE_EXTERNAL_IP` (1) and rejects the whole request
  with `Invalid flags specified`.
- The session code also used `org.deepin.service.SystemNetwork` as a D-Bus
  service name (it is only the interface name) and stored the session hook
  object without a leading slash.  On Fedora both make the portal/proxy
  checks and the session hook lookup fail.
- When NM asks for a new secret after an authentication failure, the
  password dialog was pre-filled with the old value; that encourages
  resending the same wrong password.  The Wayland dialog also used a
  `Qt::Tool`/frameless window, which Treeland cannot map as a popup.
- Also fixed upstream in 6.3.0: it masks unsupported Reapply flags, logs
  Reapply errors, uses the correct D-Bus service name and hook path, avoids
  pre-filling `RequestNew` secrets, and uses a regular Wayland dialog
  window.

### 6.3.3 hasSecret without deepin-security-loader

- Upstream 6.3.3 added `hasSecret()` and accepts only callers registered
  through `SetAllowCaller` by the closed-source `deepin-security-loader`.
  Fedora cannot ship that loader, so unprivileged callers were rejected and
  `VPNParametersChecker` treated saved VPN connections as incomplete.
- Local source: `02-has-secret-polkit-fallback.patch` in the spec keeps the
  allow-caller registry as the fast path and falls back to Polkit action
  `com.deepin.dde.network.has-secret` (active local sessions allowed,
  inactive/any denied), mirroring dde-daemon's security-loader fallback.
- Upstream PR: https://github.com/linuxdeepin/dde-network-core/pull/699.
- `NetStatus` left `m_networkActive` (and `m_hoverType`) uninitialized since
  before 6.3.3. `doUpdateStatus()` emits `hasDeviceChanged` before
  `updateQuick()` assigns `m_networkActive`, and `NetworkPlugin::itemWidget()`
  synchronously creates the quick panel and reads the bool. Clang's bool
  optimization in `setActive(bool)` turned the garbage byte (`0x73` in the
  core) into an invalid `QPalette::ColorRole` (`0x46`), so
  `QPalette::brush()` read out of bounds and `dock-network-plugin` crashed in
  `QuickButton::initStyleOption()` while `dde-tray-loader` showed
  "plugin is crashed". Local source:
  `03-initialize-network-active.patch` initializes both members in the
  `NetStatus` constructor. Upstream PR:
  https://github.com/linuxdeepin/dde-network-core/pull/700.
- 6.3.3 `ServiceFactory::createServiceObject()` also registers
  `org.deepin.dde.Network1` on the default `QDBusConnection::systemBus()`
  connection while `deepin-service-manager` loads the plugin on a dedicated
  named connection. The default connection steals the well-known name from
  the named connection that owns the object paths, so
  `/org/deepin/dde/Network1` and `/org/deepin/service/SystemNetwork` return
  `UnknownObject`. Clicking the control center Wi-Fi switch then leaves its
  `enabledable` false forever (no `EnableDevice`/`DeviceEnabled` round trip)
  and NetworkManager receives no radio-control request. 6.3.2 had the typo
  `org.deepin.dde.Network10` in the same two calls, hiding the issue. Local
  source: `04-stop-default-bus-registration.patch` removes both redundant
  calls. Upstream PR:
  https://github.com/linuxdeepin/dde-network-core/pull/702. All three
  upstream fixes are also fused on the user fork's `master`
  (`LFRon/dde-network-core` `18df7f6`).
- 6.3.3 also installs `/etc/NetworkManager/conf.d/20-keyfile-crypto-dbus.conf`
  for Deepin's patched NetworkManager; stock Fedora NetworkManager ignores
  the `crypto-dbus-*` keys.  The config is packaged to stay close to upstream
  and references the `org.deepin.dde.Uadp1` service provided by dde-daemon.

## DTK 6.7.56 / missing release tags for dtkcore, dtkgui and dtkwidget

- Upstream published `dtkcommon`, `dtklog`, `dtkdeclarative` and
  `dde-qtintegration` 6.7.56 tags on 2026-12-08, but `dtkcore`, `dtkgui`
  and `dtkwidget` only have the "chore: New release 6.7.56" commits on
  master, without tags.
- dde-application-manager 6.3.0 uses the new
  `DConfig::subpaths()`/`subpathsChanged()` API from dtkcore 6.7.56, so it
  cannot build against 6.7.55.
- Local workaround (6.7.56 only): pin those three specs to the upstream
  release commits (`30a9c480`, `8bf397c7`, `8a34d161`) and use the commit
  archive URL.  The source is still direct upstream, not a fork.
- Update 2026-12-16: upstream created the 6.7.57 tags for all DTK modules.
  The specs now use the normal version tag archives again and the commit
  pins are gone.

## dde-appearance and dde-control-center / Treeland fonts

- Old font names can be absent from Fedora's font list. At startup
  [dde-appearance](dde-appearance/README.md) resolves aliases and saves
  valid families to DConfig so a stale default cannot block later changes.
- The [control center](dde-control-center/README.md) reads current fonts
  through `DPlatformTheme` and avoids saving the first list item while
  loading the page. The same patch preserves the exact display mode rate
  so the refresh-rate selector can match the current mode.

## dde-daemon / stale dde-api pin in 6.3.0 and 6.3.1

- 6.3.0 adds the Treeland keyboard-layout helper, which imports
  `github.com/linuxdeepin/dde-api/wayland` and `.../wayland/core`.  Those
  packages first appear in dde-api 6.3.0, but the released `go.mod` still
  pins `v0.0.0-20260511093853-07ca3f2f1232` in 6.3.1 as well.  Deepin's
  Debian build uses `GO111MODULE=off` with a system `dde-api-dev`, so it
  does not notice.
- Suggested upstream fix: bump the dde-api requirement in `go.mod`/`go.sum`
  to the 6.3.0 tag commit or later.
- Local workaround: `02-dde-api-6.3-wayland.patch` updates `go.mod` and the
  two `go.sum` lines to `v0.0.0-20261210093459-f37d43e22828`.

## dde-shell

- `CMakeLists.txt` unconditionally adds `-Werror`.  Qt 6.11 deprecates
  `QSortFilterProxyModel::invalidateFilter()`, which then becomes a hard build
  failure.
- The executable is not compiled with `-fPIE`, but Fedora's default linker
  hardening passes `-pie`; linking fails with
  `relocation R_X86_64_32 ... can not be used when making a PIE object`.
- The example plugins are always built and pull in `OpenGL::GLX`.
- Suggested upstream fixes:
  - use `-Werror` only for the project's own CI, or add
    `-Wno-error=deprecated-declarations`;
  - add `-fPIE`/`POSITION_INDEPENDENT_CODE` for the `dde-shell` executable;
  - make the example plugins optional (`BUILD_EXAMPLES`);
  - use `QSortFilterProxyModel::beginFilterChange()`/`endFilterChange()` on
    Qt >= 6.10.
- Local workaround: `01-optional-examples.patch` makes examples optional;
  `02-strip-usr-include.patch` removes `/usr/include` from the imported
  OpenGL/X11 targets; `03-tray-popup-lifecycle.patch` closes tray popups
  before their shell surface is destroyed.  Upstream 6.3.0 now sets
  `WA_TranslucentBackground` before `winId()` in the dock wake-up strip, so
  `04-fix-hidden-dock-black-band.patch` was dropped.  The spec builds with
  `-DCMAKE_CXX_FLAGS="%{build_cxxflags} -Wno-deprecated-declarations"`;
  Fedora's `%build_cxxflags` already carries `-fPIE`, so the spec does not add
  it a second time.  These are distro build/runtime adaptations.

## deepin-gtk-theme / GTK3 client-side decorations

- The theme ships a compact override for the window buttons in the
  titlebar that GTK creates for a `GtkWindow`:

  ```css
  headerbar.default-decoration button.titlebutton,
  .titlebar.default-decoration button.titlebutton {
      padding: 0 0px;
      min-width: 0;
      min-height: 0;
      margin: 0;
  }
  ```

  GTK3 tags its automatically generated titlebar with
  `default-decoration`; Flutter's GTK shell uses the same path.  The
  override shrinks the normal 40px window buttons to 16x16 with about
  22px spacing, so the close button is cramped against the right edge.
  Restoring the normal button size without changing the negative margin
  then pushes it outside the titlebar.

- The same CSS uses `headerbar box.right { margin-right: -7px; }` (and
  `-3px` in the dark variants) to pull the close button flush with the
  window edge.  With the compact override removed, the regular 40px button
  plus that negative margin places the button outside the titlebar.

- Applying the margin reset globally fixes the overflow but moves every
  regular headerbar 7px away from the edge; d-feet exposes the regression.

- Suggested upstream fix: drop the compact `.default-decoration` button
  override and either remove the negative margin for `.default-decoration`
  only or stop using it for toolkits that generate their own titlebar.
  Keep the regular headerbar metrics unchanged.

- Local workaround: `02-headerbar-default-decoration.patch` removes the
  compact rules from all four GTK3 CSS files, keeps the original
  `-7px`/`-3px` margins on regular headerbars, and adds a scoped
  `margin-right: 0px` for `headerbar.default-decoration box.right` and
  `.titlebar.default-decoration box.right`.
- Maximizing a GTK 3 window changes the symbolic icon but keeps the
  `.titlebutton.maximize` class. The theme hides the symbolic icon.
  `03-maximized-restore-button.patch` uses `.maximized` to select the
  existing restore assets, including backdrop, hover and pressed states.
- Both fixes were merged as separate commits in
  [linuxdeepin/deepin-gtk-theme#169](https://github.com/linuxdeepin/deepin-gtk-theme/pull/169)
  (`f393972` and `4efc31e`) and are included in upstream tag `26.12.30`.
  The package was updated to 26.12.30 and the two local patches were
  dropped; see [deepin-gtk-theme](deepin-gtk-theme/README.md).

## deepin-icon-theme / GTK 4 window buttons use Bloom glyphs

- GTK 4 builds its window controls as `GtkImage`s with `use-fallback = TRUE`
  and the names `window-minimize-symbolic`, `window-maximize-symbolic` /
  `window-restore-symbolic` and `window-close-symbolic`
  (`gtk/gtkwindowcontrols.c`).
- `use-fallback` expands those names by dropping trailing dash components, so
  `window-maximize-symbolic` also tries `window-maximize`, and
  `open-menu-symbolic` also tries `open-menu`.
- Bloom ships no `*-symbolic` window/menu icons but does ship the plain ones
  (`actions/24/window-maximize.svg` is a "+" shape, plus
  `window-minimize.svg`, `window-close.svg`, `open-menu.svg`).  The plain Bloom
  glyph therefore replaces GNOME's symbolic icon, giving libadwaita layout with
  deepin glyphs.
- The inheritance chain has no Adwaita at all: `bloom/index.theme` declares
  only `Inherits= Papirus`.  `papirus-icon-theme` is available in Fedora but
  not installed here, so the runtime chain collapses to
  `bloom -> hicolor` (`GTK_DEBUG=icontheme` reports
  `Current icon themes bloom hicolor`).
- Ordering matters.  GTK inserts each `Inherits` entry recursively and then
  `g_list_reverse()`es the theme list, so earlier entries have higher
  priority.  Papirus itself ships `window-*-symbolic` and
  `open-menu-symbolic`, so `Papirus,Adwaita` would still yield Papirus glyphs;
  `Adwaita` has to come first.
- GTK 3 is unaffected: its title buttons come from the theme's
  `gtk-3.0/assets/titlebutton-*.png`, not from the icon theme.
- Suggested upstream fix: put `Adwaita` first and keep `Papirus` after it:
  `Inherits=Adwaita,Papirus,hicolor`, with `adwaita-icon-theme` as a
  dependency.  The theme's own icons still win, so Bloom keeps its desktop
  icons while symbolic window/menu icons resolve to Adwaita.
- Local fix: [deepin-icon-theme](deepin-icon-theme/README.md) applies
  `02-inherit-adwaita.patch` to `bloom/index.theme` and requires
  `adwaita-icon-theme`. Papirus remains optional.

## deepin-gtk-theme / no GTK 4 stylesheet (intentional)

- Upstream has no `gtk-4.0` directory; `/usr/share/themes/deepin{,-dark}`
  contains only `gtk-2.0` and `gtk-3.0`.
- For this Remix that is the desired state: GTK 3 follows the deepin look,
  GTK 4 stays stock (built-in `Default` for plain GTK 4, libadwaita's own
  stylesheet for `Adw.*` apps).  `gtk-theme-name=deepin` simply has no effect
  on GTK 4, and neither does `Adwaita`/`Default` (none of them ships a
  `gtk-4.0` directory).
- If GTK 4 ever needs theming, two constraints apply: a plain GTK 4 process
  cannot `@import` a libadwaita gresource (the CSS must be vendored), and GTK
  4.24.2 does not evaluate `@media (prefers-color-scheme: dark)` inside a theme
  stylesheet, so the dark variant has to be unwrapped into `gtk-dark.css` and
  selected by `color-scheme=prefer-dark`.

## util-dfm

- `src/dfm-burn/dfm-burn-lib/private/dsm3hash.cpp` calls `EVP_sm3()`.
  OpenSSL 4 still declares it but no longer exports it from `libcrypto`.
- Suggested upstream fix: `EVP_get_digestbyname("SM3")` (works with OpenSSL 3
  and 4), or use `EVP_MD_fetch(NULL, "SM3", NULL)`.
- Local workaround: `01-openssl4-sm3.patch` changes the call to
  `EVP_get_digestbyname("SM3")`; `openssl-compat` provides the runtime symbol
  for the proprietary binaries.

## dde-wlroots / wlroots

- Upstream split wlroots out of Treeland into `dde-wlroots`, which is now a
  build-only static archive; Treeland consumes it through
  `pkgconfig(dde-wlroots)`.
- dde-wlroots checks `pixman-1 >= 0.46.4`; Fedora 45 ships 0.46.2.
- Suggested upstream fix: relax the check or make the pixman feature
  conditional; the DRM backend only needs the older API.
- Local workarounds: `dde-wlroots/01-relax-pixman.patch` and
  `dde-wlroots/02-pnpids-no-heredoc.patch` (the build shell consumes the
  here-document around the generated PNP ID cases).
- Treeland no longer vendors wlroots; the old Treeland pixman/PNP-ID patch
  files are no longer used.

## dde-file-manager

- Fedora lacks `libappimage`. The first two patches disable AppImage
  thumbnails and drop the corresponding `dfm6-base.pc` dependency.
  The old Qt 6.11 `QString::arg()` edit is no longer in the patch.
- Dynamically loaded plugins need to share the host's event converter.
  The framework defines the callback in `event.cpp` instead of the header.
- Installing `dfm-trash.sh` and `dde-property-dialog` as data files
  caused `203/EXEC`. CMake now installs them as programs.
- On Wayland a grabbing completion popup could lose the key release and
  repeat the last character in the address bar. DFM keeps focus in the
  address bar with a non-activating popup. X11 retains the normal popup.
- See the [five patches in spec order](dde-file-manager/README.md).
  The move from `/usr/etc` to `/etc` is a separate `%install` step.

## dde-daemon / dde-api Makefiles

- `make build` calls `deepin-policy-ts-convert` to regenerate polkit policies.
  That tool is not packaged in Fedora and the generated policy files are
  already in the source tree.
- `dde-daemon` installs units into `/lib/systemd` and libraries into `/usr/lib`
  regardless of the Fedora libdir; `dde-api` installs its library into
  `/usr/lib`.
- Suggested upstream fixes: ship pre-generated policy files, use
  `$(DESTDIR)$(PREFIX)/$(LIBDIR)` (or `GNUInstallDirs`), and install unit files
  with `CMAKE_INSTALL_FULL_SYSTEMDUNITDIR`/`_userunitdir`.
- Local workaround: skip policy regeneration and move files in the spec.

## dde-tray-loader

- [The applet patch](dde-tray-loader/README.md) sets translucency before
  reparenting or creating a native window. Setting it later left some
  tray popups with opaque black backgrounds.
- `keybord_layout.json` is installed under `${CMAKE_INSTALL_PREFIX}/etc` when
  the prefix is `/usr`, producing `/usr/etc/dde-dock/...`.
- Suggested upstream fix: use `CMAKE_INSTALL_FULL_SYSCONFDIR`.
- Local workaround: move `/usr/etc/dde-dock` to `/etc/dde-dock` in `%install`.

## deepin-compressor

- [Three runtime patches](deepin-compressor/README.md) store small Deflate
  blocks verbatim to avoid CRC errors, exclude the write-only `pzip` from
  reads and appends, and search Qt's library directory for plugins on Fedora.
- `cmake/translation-generate.cmake` hard-codes `QT_LRELEASE` to
  `/lib/qt6/bin/lrelease`.
- Suggested upstream fix: use the `Qt6::lrelease` target or
  `${QT6_INSTALL_PREFIX}/${QT6_INSTALL_BINS}/lrelease`.
- Local workaround: spec rewrites the path to `%{_qt6_bindir}/lrelease`.

## deepin-deepinid-client

- The client pulls in Qt6 WebEngine, WebChannel and WebEngineWidgets.  This is
  a very large dependency for a login dialog; a lighter WebView or an
  out-of-process browser handoff would be preferable.

## deepin-authenticate (proprietary)

- The binaries import OpenSSL 3.0 `EVP_sm4_cbc()`/`EVP_sm4_ecb()` and
  `EVP_sm3()`, which OpenSSL 4 no longer exports.
- Suggested upstream fix: rebuild against OpenSSL 3/4 provider APIs or link
  the compatibility library.
- Local workaround: `openssl-compat` and `deepin-authenticate-compat`.

## dde-seatd

- On Fedora, logind can start `kmsconvt` on a compositor VT if its tty is
  closed. The resulting keyboard reset can turn Alt+F4 into a VT switch.
  [dde-seatd](dde-seatd/README.md) holds the tty open for the grouped VT's
  lifetime. [DDM](ddm/README.md) separately conflicts with `kmsconvt` on
  the initial greeter VT and releases each user's grouped VT on logout.

## deepin-desktop-base / deepin-default-settings

- Upstream data includes Debian-specific `/etc/lsb-release`, apt templates,
  PAM/sudoers/X11/sysctl configurations and LightDM snippets.
- These must not be installed on Fedora.  The specs install only the safe
  skel/XDG/version data and leave `/etc/lsb-release` to `fedora-release`.

## SeetaFace modules

- The 2.8-era CMake projects do not include `<cstdlib>`, `<functional>` or
  `<memory>` explicitly; GCC 16 fails on `std::malloc`, `std::function` and
  `std::allocator`.
- `seetaface-quality-assessor` forces its install prefix into a source-tree
  `build/` directory, ignoring `CMAKE_INSTALL_PREFIX`/`SEETA_INSTALL_PATH`.
- The common `include/seeta/Common/Struct.h` headers are installed by every
  module.  They should be provided by one common development package.
- Local workaround: the specs build with
  `-include cstdlib -include functional -include memory`, a small
  `01-install-prefix.patch` for the quality assessor, and a
  `seetaface-common` package from `seetaface-boxes`.

## deepin-face

- `deepin-face.pro` hard-codes `-L/usr/lib/auto`, `-L/usr/lib`, the Debian
  `c++/8` include path and the debug anti-spoofing library name
  `SeetaFaceAntiSpoofingX600d`.
- The systemd unit is installed to `/lib/systemd/system` instead of the
  Fedora `/usr/lib/systemd/system`.
- The service runs as the `deepin-daemon` user; the user is provided by
  `dde-api`'s `deepin-daemon.conf` sysusers file.
- Local workaround: `01-fedora-paths.patch` plus a spec `sed` for the unit
  path.

## deepin-ocr-plugin-manager / deepin-image-viewer

- Both projects require `opencv_mobile`, a Debian-specific packaging of an
  old OpenCV tree.  Fedora provides the system OpenCV 4 as `opencv4.pc`; the
  code only uses the core, imgproc and highgui modules.
- `deepin-ocr-plugin-manager` calls `ncnn::Extractor::set_vulkan_compute()`,
  which current ncnn releases removed.  The call only tuned per-extractor
  Vulkan usage; `create_extractor()` already follows the network option.
- Suggested upstream fixes: make the OpenCV pkg-config name a build option
  (`opencv4`/`opencv_mobile`) and drop the obsolete per-extractor Vulkan
  switch.
- Local workaround: `01-fedora-deps.patch` in the OCR manager spec and
  `01-system-opencv.patch` in the image viewer spec.

## deepin-reader

- The release tarball's `3rdparty/deepin-pdfium` copy contains
  `DPdfDoc::fileIdentifier()` and `DPdfPage::imageObjectRects()`, but the
  deepin-pdfium 1.5.8 release does not.  A source build against the system
  library therefore fails to compile.
- Building the bundled copy is the upstream default, but it drops a private
  `libdeepin-pdfium-reader` into the build and installs a conflicting
  `deepin-pdfium.pc`.
- Suggested upstream fix: release a deepin-pdfium version containing these
  two APIs, or make the reader depend on the released API only.
- Local workaround: `01-backport-reader-api.patch` in the deepin-pdfium spec
  backports the two methods; the reader builds with
  `-DUSE_PDFIUM_BUNDLE=OFF`.
- OFD support is disabled (`-DOFD_SUPPORT=OFF`) because Fedora does not ship
  the Rust `rofd-ffi` library.  PDF, DjVu, XPS/OXPS and DOCX remain enabled.
- DOCX conversion needs Fedora's `pandoc-cli` package (the binary is still
  named `pandoc`).

## deepin-scanner

- `cmake/translation-generate.cmake` treats a missing
  `Qt6_LUPDATE_EXECUTABLE`/`Qt6_LRELEASE_EXECUTABLE` as a reason to hard-code
  `/lib/qt6/bin/lupdate` and `/lib/qt6/bin/lrelease`.  Fedora installs the
  tools in `%{_qt6_bindir}`.
- Suggested upstream fix: use `find_program()` with `QT6_INSTALL_PREFIX` /
  `QT6_INSTALL_BINS`, or the Qt6 imported targets.
- Local workaround: the spec rewrites the fallback to `%{_qt6_bindir}`.

## deepin-system-monitor

- The build always runs `deepin-policy-ts-convert` and
  `deepin-desktop-ts-convert` to regenerate the polkit policy and desktop
  file.  Fedora does not ship these Deepin gettext helpers.
- Suggested upstream fix: install the translated files as shipped, or make
  the converters optional build-time tools.
- Local workaround: `01-skip-ts-convert.patch` drops the regeneration
  targets in the application and system server and uses the shipped files.
  Upstream 6.5.53's card-only plugin supersedes the old tray carrier patch.

## deepin-voice-note

- `src/common/vnotea2tmanager.cpp` constructs a `QJsonDocument` but only
  includes `<QJsonParseError>`; Qt 6.11 no longer provides the transitive
  include.
- `assets/translate_generation.sh` calls bare `lupdate`/`lrelease`.  Fedora
  installs the Qt 6 tools as `lupdate-qt6`/`lrelease-qt6` in `/usr/bin`.
- Suggested upstream fix: include `<QJsonDocument>` explicitly and use the
  Qt CMake targets or a `command -v` fallback for the translation tools.
- Local workaround: `01-fedora-build-fixes.patch`, which also keeps the 77
  translation `.qm` files in the package.

## deepin-font-manager

- Earlier versions used `Q_PLUGIN_METADATA` with IID macros defined only
  in DFM headers, causing `Parse error at "IID"` with Qt 6.8+ moc.
  Upstream now defines the IIDs in `main.cpp`.
- The preview plugin install destination hard-codes `lib/`, which bypasses
  `CMAKE_INSTALL_LIBDIR` and installs into `/usr/lib` on x86_64.
- The remaining hunk in `01-qt6-moc-iid.patch` only changes the plugin
  destination to use `CMAKE_INSTALL_LIBDIR`.

## dde-seatd / DDM control socket

- DDM 0.5.0 requires `dde-seatd.service` and connects to
  `/run/dde-seatd-control.sock`.  The 0.9.3 tag only provides the old
  `seatd.service`/`/run/seatd.sock` interface and uses the `libseat` name.
- The 0.9.3-3 tag provides the control socket, renames the daemon to
  `dde-seatd`, and installs `libdde-seat` so it can coexist with Fedora's
  `libseat`.
- The package used here is built from 0.9.3-3; Fedora's `seatd` package is
  not required.

## ddm / pam_systemd

- DDM's Fedora PAM stack uses `pam_systemd.so`, but Fedora splits that module
  into `systemd-pam`.  Without it, `pam_open_session` fails with
  `Module is unknown` and DDM cannot open the user session.
- Local fix: the `ddm` package requires `systemd-pam`.

## dtkdeclarative / Qt 6.11 QML palette

- `DTK.makeIconPalette()` was declared with `const QQuickPalette *`.
  Qt 6.11's QML engine cannot build a meta object for that const pointer
  during a QML call and crashes in
  `QtPrivate::MetaObjectForType<const QQuickPalette *>`.
- Local fix: `01-qt611-palette.patch` changes the invokable to take a
  non-const `QQuickPalette *`, matching the QML property type.

## deepin-image-viewer / RAW plugin

- The `xraw` plugin used to dereference a null device when
  `QImageReader::supportedImageFormats()` enumerated formats, crashing
  applications including Treeland.
- Fixed upstream in 6.1.8: `capabilities()` now checks for a null device.
  [The packaging](deepin-image-viewer/README.md) dropped
  `02-raw-plugin-null-device.patch` and retains only the OpenCV patch.

## dde-account-faces

- `accountsservice` owns `/var/lib/AccountsService/icons` with mode 0775;
  `dde-account-faces` owned the same directory with 0755, which RPM treats
  as a file conflict.
- Local fix: list the contents (`icons/*`) instead of owning the directory.

## COPR build order and dependency cycles

The first COPR import exposed three packaging mistakes that made the build
graph cyclic.  They were fixed without bootstrap packages:

- `dde-tray-loader` does not depend on `dde-shell` in upstream Debian
  packaging; it only has `Breaks: dde-shell (<< 2.0.55)`.  Our spec had a hard
  `Requires: dde-shell`, which closed a cycle because `dde-shell` needs
  `dde-tray-loader-devel` at build time.  The runtime requirement is now
  `dde-daemon`, matching upstream.
- `dde-daemon` does not depend on `dde-session` upstream.  Our spec added that
  reverse dependency, which pulled `dde-polkit-agent` into every buildroot
  that installed `dde-application-manager-devel`.
- `dde-daemon` still uses PolicyKit, but now declares `dde-polkit-agent` as a
  `Recommends`.  `dde-session` and the `dde-desktop` comps group require the
  agent explicitly.  COPR/mock buildroots use `install_weak_deps=0`, so the
  weak dependency does not recreate the cycle during builds.

Other dependency-name fixes found by resolving every spec's BuildRequires in a
clean Fedora 45 root:

- `pkgconfig(libmount)` is `pkgconfig(mount)` on Fedora.
- `pkgconfig(libgudev-1.0)` is `pkgconfig(gudev-1.0)`.
- `pkgconfig(utf8proc)` is `pkgconfig(libutf8proc)`.
- `dtk6log`'s CMake package version is `0.7.54` by upstream design, even
  though the RPM version is `6.7.54`; `dtk6core` no longer requires a
  `cmake(Dtk6Log) >= 6.7.54` version.
- `util-dfm`'s `dfm6-search.pc` listed the CMake names `Boostsystem` and
  `Threads` as pkgconfig modules.  They are removed.
- `dde-file-manager`'s `dfm6-base.pc` listed `libappimage`, which Fedora does
  not ship and the AppImage code is disabled.  It is removed from the pc file.
- `dareader-libs` required a `dareader` base package that the spec never
  produced; the bogus requirement is gone.
