# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global srcname dde-qtintegration

Name:           deepin-qt6integration
Version:        6.7.58
Release:        1%{?dist}
Summary:        Qt 6 platform integration plugins for the Deepin desktop
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-qtintegration
Source0:        %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz
# QStyle allows a null widget; QQC2 style items pass nullptr for QML controls.
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-qtintegration/01-fix-null-toolbutton.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6WidgetsPrivate)
BuildRequires:  cmake(DtkBuildHelper)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  pkgconfig(mtdev)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)

Requires:       dtk6widget
Requires:       qt6-qtbase-gui

%description
Deepin Qt 6 integration provides the Deepin platform theme, icon engine,
image format plugins and the Chameleon widget style.

%prep
%autosetup -n %{srcname}-%{version} -p1

%build
%cmake -GNinja -DDTK5=OFF -DENABLE_QT_XDG_ICON_LOADER=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_qt6_plugindir}/iconengines/libdicon.so
%{_qt6_plugindir}/iconengines/libdsvgicon.so
%{_qt6_plugindir}/imageformats/libdci.so
%{_qt6_plugindir}/imageformats/libdsvg.so
%{_qt6_plugindir}/platformthemes/libqdeepin.so
%{_qt6_plugindir}/styles/libchameleon.so

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.7.58-1
- Update to 6.7.58: mark the Deepin platform theme with
  `_d_hasDeepinPlatformTheme` for Portal-wrapped theme detection.
- Keep 01-fix-null-toolbutton.patch (applies cleanly).

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -O2.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-1
- Update to 6.7.57.
- Keep the null-ToolButton guard; the upstream release only bumps the
  version.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-1
- Update to 6.7.56.
- Keep the null-ToolButton guard; upstream still dereferences the
  widget without checking it.

* Sun Dec 06 2026 mozixun <mozixun@fedoraproject.org> - 6.7.55-2
- Check the widget pointer before reading the calendar ToolButton property.
  Qt Quick Controls render QQC2 ToolButtons without a QWidget, so the
  Chameleon style must not dereference a null widget here.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.7.55-1
- Update to 6.7.55.
* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-1
- Initial Fedora package (Qt 6 only).
