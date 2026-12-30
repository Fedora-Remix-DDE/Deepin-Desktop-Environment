# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-control-center
Version:        6.3.3
Release:        1%{?dist}
Summary:        Control center for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-control-center
Source0:        %{url}/archive/%{version}/dde-control-center-%{version}.tar.gz
Source1:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-control-center/fedora-dde-remix-logo.svg
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-control-center/01-fedora-branding.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-control-center/02-skip-ts-convert.patch
Patch2:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dde-control-center/03-treeland-font-state.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Multimedia)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6QmlModelsPrivate)
BuildRequires:  cmake(Qt6QuickPrivate)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  pkgconfig(wlr-protocols)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Tools)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(DDEShell)
BuildRequires:  cmake(TreelandProtocols)
BuildRequires:  cmake(PolkitQt6-1)
BuildRequires:  pkgconfig(dareader)
BuildRequires:  pkgconfig(dde-dock)
BuildRequires:  pkgconfig(libdeepin_pw_check)
BuildRequires:  pkgconfig(libcrypt)
BuildRequires:  pkgconfig(libffmpegthumbnailer)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  openssl-devel
BuildRequires:  doxygen
BuildRequires:  gtest-devel
BuildRequires:  qt6-linguist

Requires:       dde-daemon
Requires:       dde-shell
Requires:       deepin-pw-check
Requires:       dareader
Requires:       polkit
Requires:       fcitx5

%description
The Deepin Control Center is the settings application for the Deepin desktop
environment.  It provides display, sound, network, Bluetooth, keyboard,
mouse, power, personalization and account settings.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the dde-control-center plugin development files.

%prep
%autosetup -n dde-control-center-%{version} -p1

%build
export PATH=%{_qt6_bindir}:$PATH
%cmake -GNinja \
  -DDVERSION=%{version} \
  -DENABLE_WARNINGS_AS_ERRORS=OFF \
  -DDISABLE_AUTHENTICATION=OFF \
  -DDISABLE_PRIVACY_PLUGIN=ON \
  -DDISABLE_LANGUAGE=OFF \
  -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
install -Dm644 %{SOURCE1} %{buildroot}%{_datadir}/dde-control-center/logo/fedora-dde-remix-logo.svg

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-control-center
%{_bindir}/dde-security-question-helper
%{_libexecdir}/deepin/dde-control-center
%{_libdir}/libdde-control-center.so.6*
%{_libdir}/libdcc-shared-utils.so.6*
%{_libdir}/libdcc-wallpaper-thumbnailer.so
%{_libdir}/libdisplay-wayland-client.so
%{_libdir}/dde-control-center/
%{_libdir}/dde-grand-search-daemon/plugins/searcher/
%{_datadir}/applications/org.deepin.dde.control-center.desktop
%{_datadir}/dbus-1/services/org.deepin.dde.ControlCenter1.service
%{_datadir}/dde-control-center/
%{_prefix}/lib/dde-dock/plugins/
%{_datadir}/dde-dock/
%{_datadir}/dock-bluetooth-plugin/
%{_datadir}/dock-brightness-plugin/
%{_datadir}/dock-eye-comfort-mode-plugin/
%{_datadir}/dock-sound-plugin/
%{_datadir}/dock-wirelesscasting-plugin/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/org.deepin.dde.control-center.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/org.deepin.dde.control-center.json
%{_datadir}/dsg/configs/org.deepin.dde.control-center/
%{_datadir}/dsg/configs/org.deepin.dde.dock/
%{_datadir}/dsg/configs/org.deepin.dde.tray-loader/
%{_datadir}/dsg/configs/org.deepin.region-format.json
%{_datadir}/metainfo/org.deepin.dde.controlcenter.metainfo.xml
%{_userunitdir}/org.deepin.dde.control-center.service
%{_userunitdir}/org.deepin.dde.control-center-settings.service
%{_bindir}/dde-control-center-settings
%{_libexecdir}/deepin/dde-control-center-settings
%{_datadir}/dbus-1/services/org.deepin.dde.ControlCenter.Settings1.service

%files devel
%{_includedir}/dde-control-center/
%{_libdir}/libdde-control-center.so
%{_libdir}/libdcc-shared-utils.so
%{_libdir}/cmake/DdeControlCenter/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3: stabilize Treeland display mode switching/layout,
  recognize AVI wallpaper previews, and refresh Deepin ID sync warnings.
- All three local patches still apply cleanly.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-3
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2
- Package the new libdisplay-wayland-client.so shared library installed by
  upstream 6.3.2 for the display and dock plugins.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.
- Refresh 03-treeland-font-state.patch without the display refresh-rate
  hunk; upstream now normalizes refresh-rate precision with roundedRate().

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.
- Add pkgconfig(libcrypt) for the new security question helper and package
  /usr/bin/dde-security-question-helper.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-3
- Read the authoritative Treeland font state from DPlatformTheme instead
  of the stale compatibility values in dde-appearance.
- Only persist font changes on user activation, so loading the font page
  no longer rewrites the Treeland configuration with the first list item.
- Keep raw output mode refresh rates so the current refresh rate matches
  the rate list and is not displayed as an empty value.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.
- Package the new settings data service: /usr/bin and libexec wrappers,
  the ControlCenter.Settings1 D-Bus service and its user unit.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Tue Dec 01 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Rename the edition string to "Fedora Remix DDE" on the system
  information page.

* Tue Dec 01 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Use the Fedora Remix DDE logo instead of the Fedora logo on the system
  information page.
- Keep the logo at the previous 86 px height when scaling the SVG.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Build with DVERSION=6.2.1 so the application reports the RPM version.
- Add 5px more space between the Fedora logo and the copyright text.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Update to 6.2.1.
- Add Fedora Remix DDE branding: report Fedora, the Fedora release number
  and the Fedora Remix DDE edition on the system information page, and show
  the Fedora logo instead of the Deepin one.
- Do not require deepin-desktop-ts-convert; install the shipped desktop file.
- Package the dock plugins added in 6.2.1 (sound, Bluetooth, brightness,
  eye comfort mode and wireless casting).
- Add the Qt6 Svg/Widgets, Dtk6Widget, dde-dock and Xcursor build
  requirements used by the new dock plugins.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.113-3
- Add wlr-protocols for the Treeland integration.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.113-2
- Add cmake(Qt6CorePrivate), required by Qt6 private components.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.1.113-1
- Initial Fedora package.
