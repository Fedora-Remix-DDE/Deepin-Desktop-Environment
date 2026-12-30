# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-appearance
Version:        6.3.3
Release:        1%{?dist}
Summary:        Appearance service for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-appearance
Source0:        %{url}/archive/%{version}/dde-appearance-%{version}.tar.gz
Patch1:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dde-appearance/02-normalize-fonts.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  dde-api-devel
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6GlobalAccel)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gsettings-qt6)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xcb-render)
BuildRequires:  pkgconfig(xcb-cursor)

Requires:       deepin-service-manager
Requires:       gsettings-qt6
Requires:       gsettings-desktop-schemas
Requires:       gtk3
Requires:       fontconfig

%description
dde-appearance provides the DDE appearance service: themes, icons, cursors,
fonts, wallpapers and the fake window manager used by Treeland sessions.

%prep
%autosetup -n dde-appearance-%{version} -p1

%build
%cmake -GNinja
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-fakewm
%{_libdir}/deepin-service-manager/libplugin-dde-appearance.so
%{_datadir}/deepin-service-manager/user/plugin-dde-appearance.json
%{_datadir}/dsg/configs/org.deepin.dde.appearance/
%{_datadir}/dbus-1/services/com.deepin.wm.service
%{_datadir}/dbus-1/services/org.deepin.dde.Appearance1.service
%{_datadir}/dde-appearance/
%{_datadir}/plugin-dde-appearance/translations/
%{_userunitdir}/dde-fakewm.service

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3; 02-normalize-fonts.patch still applies.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.
- Drop 01-gtk-wayland-settings.patch; upstream 6.3.2 implements the
  GSettings and GTK 3/4 settings.ini synchronization itself.
- Keep 02-normalize-fonts.patch.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-3
- Resolve configured font families through fontconfig when they are not
  installed under the exact old Deepin name, and persist the canonical
  family ids at startup.  This prevents Source Han Sans SC / Noto Mono
  defaults from blocking every font and font-size update.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.

* Fri Dec 04 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-3
- Fix the GSettings write path: QGSettings uses camelCase key names
  (gtkTheme, iconTheme, fontName, cursorTheme, cursorSize, colorScheme,
  buttonLayout).  The previous dash-separated names made keys() lookups
  fail and set() silently do nothing, so only settings.ini was updated
  and native GTK3/Wayland applications kept using Adwaita.

* Fri Dec 04 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-2
- Sync GTK theme, icon, font, cursor and window button layout to
  standard GSettings and GTK settings.ini on Treeland, so native
  GTK3/GTK4 and Linglong/Flatpak applications see the DDE appearance
  instead of Adwaita and a close-only caption button set.
- Create GTK settings.ini on first use instead of silently skipping it.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Require dde-api-devel directly instead of cmake(DDEAPI).

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
