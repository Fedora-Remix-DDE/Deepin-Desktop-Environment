# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit 8ee02b9005a47f0a7b7baefd0a4828ae713096f5
%global shortcommit 8ee02b90
%global debug_package %{nil}

Name:           xdg-desktop-portal-dde
Version:        6.3.3
Release:        1.20261230git%{shortcommit}%{?dist}
Summary:        Deepin backend implementation for xdg-desktop-portal
License:        LGPL-3.0-or-later AND LGPL-2.1-or-later AND BSD-3-Clause AND (Apache-2.0 OR LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only)
URL:            https://github.com/Fedora-Remix-DDE/xdg-desktop-portal-dde-enhanced
Source0:        %{url}/archive/%{commit}/xdg-desktop-portal-dde-enhanced-%{commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  python3
BuildRequires:  pkgconfig
BuildRequires:  systemd-rpm-macros
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Qt6WaylandScannerTools)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6Declarative)
BuildRequires:  cmake(TreelandProtocols) >= 0.9.0
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wlr-protocols)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(gsettings-qt6)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  dbus-daemon

Requires:       xdg-desktop-portal >= 1.22.0
Requires:       xdg-desktop-portal-gtk
Requires:       dde-services >= 1.0.51
Requires:       gsettings-desktop-schemas

%description
xdg-desktop-portal-dde provides the Deepin implementation of the
desktop-agnostic xdg-desktop-portal backend.  It exposes DDE dialogs and
services for desktop settings, screenshots, screen cast, wallpaper,
notifications, file selection, access and global shortcuts to sandboxed
applications.

%prep
%autosetup -n xdg-desktop-portal-dde-enhanced-%{commit}

%build
%cmake -GNinja -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%post
%systemd_user_post xdg-desktop-portal-dde.service

%preun
%systemd_user_preun xdg-desktop-portal-dde.service

%postun
%systemd_user_postun_with_restart xdg-desktop-portal-dde.service

%files
%license LICENSE LICENSES/
%doc README.md
%{_libexecdir}/xdg-desktop-portal-dde
%{_libdir}/libxdg-desktop-portal-dde-wayland.so
%{_datadir}/xdg-desktop-portal/portals/dde.portal
%{_datadir}/xdg-desktop-portal/dde-portals.conf
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.dde.service
%{_userunitdir}/xdg-desktop-portal-dde.service
%{_datadir}/xdg-desktop-portal-dde/translations/
%{_datadir}/dsg/icons/portal-screencast.dci

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1.20261230git8ee02b90
- Rebase onto upstream 6.3.3 (a610f538): adopt the GBM render-node fd leak
  fix and public inheritance for the cursor capture session, while keeping
  the local screenshot, PipeWire screencast, settings and GlobalShortcuts
  fixes.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-4.20261226git8b28ba86
- Build with Clang, -O3, ThinLTO and ld.lld.
* Sat Dec 26 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-3.20261226git8b28ba86
- Forward gtk-im-module through the Settings portal so GTK 4 on Wayland
  selects its Wayland text-input backend instead of falling back to the
  built-in "simple" module, restoring input methods in GTK 4 applications.
- Keep the native DDE appearance reliability fixes and update the fork pin
  to 8b28ba86.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2.20261225git3aed33a7
- Fix a compile error in the settings service by making the session bus
  connection mutable before calling QDBusConnection::connect().

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1.20261225git3aed33a7
- Rebase the Fedora Remix fork onto upstream 6.3.2 (8fac284) while keeping
  the upstream RemoteDesktop portal and GSettings Settings passthrough.
- Preserve the local screenshot, screencast and GlobalShortcuts fixes and
  the native DDE appearance reliability fixes; drop the redundant direct
  xdg-desktop-portal-gtk query bridge.
- Build with gsettings-qt6 and xkbcommon and require gsettings-desktop-schemas.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2.20261216git9deff60
- Rebase on upstream master 38fd782 and use native DDE Settings on Wayland
  and X11, with the Qt palette as a fallback.
- Supplement missing settings from the GTK backend without forwarding
  conflicting color-scheme or accent-color changes.
- Handle empty ReadAll filters, appearance service restarts, delayed replies
  and Treeland appearance protocol removal and rebinding.
- Require TreelandProtocols 0.9.0 or newer for the appearance observer.

* Tue Dec 15 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1.20261215git27f0f73
- Sync the Fedora Remix fork with upstream xdg-desktop-portal-dde 6.3.0.
- Make ScreenCast Start asynchronous and cancelable, and keep the source
  chooser out of the first captured frame.
- Own and bound restore_data, add a buffer-negotiation watchdog and DMA-BUF
  to SHM fallback, unique PipeWire stream names and bounded damage requests.
- Compose screenshots behind one all-output barrier, encode off the main
  thread, and support integer/fractional mixed-DPI scaling.
- Implement PickColor, export Notification on Wayland, and time-bound the
  Access dialog withdrawal synchronization.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 1.1.12-5.20261209git3e267cd
- Rebuild against Qt 6.12.

* Wed Dec 09 2026 mozixun <mozixun@fedoraproject.org> - 1.1.12-4.20261209git3e267cd
- Pick up the Fedora Remix commit that stops ListShortcuts from returning
  enabled-but-inactive persisted shortcuts. Chromium/Electron apps (e.g.
  Bilibili) use ListShortcuts to decide whether to call BindShortcuts;
  returning a stale record after logout/relogin made them skip BindShortcuts,
  leaving the global shortcut unbound.
- Includes the regression test for enabled-but-inactive history.

* Fri Dec 04 2026 mozixun <mozixun@fedoraproject.org> - 1.1.12-3.20261204git367d19e
- Switch to the xdg-desktop-portal-dde-enhanced master branch.
- Route org.freedesktop.impl.portal.Settings to xdg-desktop-portal-gtk.
  The DDE backend does not export the Settings interface, so sandboxed
  GTK applications using GTK_USE_PORTAL=1 (Linglong, Flatpak) fell back
  to Adwaita and a close-only decoration layout.
- Stop advertising the unimplemented Settings interface in dde.portal.
- Require xdg-desktop-portal-gtk for the Settings backend.
- Pick up the screencast and screenshot capture fixes from the fork.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 1.1.12-1.20261126git37173fa
- Initial Fedora package for the DDE xdg-desktop-portal backend.
- Use the LFRon master branch with the screen-recorder integration fixes.
