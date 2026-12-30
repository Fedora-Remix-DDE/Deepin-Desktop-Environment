# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-tray-loader
Version:        6.3.3
Release:        1%{?dist}
Summary:        Tray plugin loader and dock plugins for DDE
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-tray-loader
Source0:        %{url}/archive/%{version}/dde-tray-loader-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-tray-loader/01-applet-window-translucency.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6WidgetsPrivate)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6Tools)
BuildRequires:  cmake(KF6WindowSystem) >= 6.6
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-image)
BuildRequires:  pkgconfig(xcb-damage)
BuildRequires:  pkgconfig(xcb-composite)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcb-util)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xcb-xtest)
BuildRequires:  pkgconfig(xcb-res)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-aux)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xtst)
BuildRequires:  pkgconfig(cups)

# The loader is started by dde-shell through dde-tray-loader.target.  Do not
# add a hard dde-shell requirement here: dde-shell BuildRequires this
# package's -devel files, and a runtime requirement would create a build cycle.
Requires:       dde-daemon

%description
dde-tray-loader provides the tray plugin loader, the tray plugin interface
library and the standard dock/tray plugins for DDE.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the dde-dock plugin interfaces and CMake/pkg-config
files.

%prep
%autosetup -n dde-tray-loader-%{version} -p1

%build
%cmake -GNinja -DDTL_BUILD_WITH_QT6=ON -DBUILD_TESTING=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install
mkdir -p %{buildroot}%{_sysconfdir}
if [ -d %{buildroot}%{_prefix}/etc/dde-dock ]; then mv %{buildroot}%{_prefix}/etc/dde-dock %{buildroot}%{_sysconfdir}/; fi

%files
%license LICENSES/
%doc README.md
%{_libexecdir}/trayplugin-loader
%{_prefix}/lib/dde-dock/plugins/
%{_datadir}/dde-dock/
%{_datadir}/trayplugin-loader/translations/
%{_datadir}/dsg/configs/org.deepin.dde.dock/
%{_datadir}/dsg/configs/org.deepin.dde.tray-loader/
%{_qt6_plugindir}/wayland-shell-integration/libplugin-shell.so
%{_libdir}/libdde-trayplugin-interface.so.2*
%config(noreplace) %{_sysconfdir}/dde-dock/indicator/keybord_layout.json
%{_userunitdir}/dde-tray-loader.target
%{_userunitdir}/dde-tray-loader@.service
%{_userunitdir}/dde-tray-loader.target.wants/

%files devel
%{_includedir}/dde-dock/
%{_includedir}/dde-tray-loader/
%{_libdir}/libdde-trayplugin-interface.so
%{_libdir}/pkgconfig/dde-dock.pc
%{_libdir}/pkgconfig/dde-tray-loader.pc
%{_libdir}/cmake/DdeTrayLoader/
%{_libdir}/cmake/DdeDock/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3: refresh SNI tray icons when IconThemePath changes.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -Ofast.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.
- Refresh the applet translucency patch; the new mail tray plugin is
  installed under the already packaged dde-dock plugins directory.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Prepare applet popup windows as top-level translucent surfaces before
  winId(), so network and Bluetooth applets keep their alpha channel on
  Qt 6.11 instead of rendering an opaque black background.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Add wayland-protocols so WAYLAND_PROTOCOLS_DATADIR is set.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Match upstream: require dde-daemon, not dde-shell/dde-application-manager.
  This removes the dde-shell <-> dde-tray-loader build cycle.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
