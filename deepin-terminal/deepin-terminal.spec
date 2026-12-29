# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-terminal
Version:        6.5.43
Release:        4%{?dist}
Summary:        Terminal emulator for the Deepin desktop environment
License:        GPL-3.0-or-later AND BSD-3-Clause
URL:            https://github.com/linuxdeepin/deepin-terminal
Source0:        %{url}/archive/%{version}/deepin-terminal-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6WidgetsPrivate)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(lxqt2-build-tools)
BuildRequires:  qt6-linguist
BuildRequires:  pkgconfig(atspi-2)
BuildRequires:  pkgconfig(chardet)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(libutf8proc)
BuildRequires:  uchardet-devel

Requires:       hicolor-icon-theme
Recommends:     deepin-manual

%description
Deepin Terminal is a terminal emulator with workspace, multiple windows,
remote management and quake mode support.

%prep
%autosetup -n deepin-terminal-%{version} -p1
sed -i 's|SHARED|STATIC|' 3rdparty/terminalwidget/CMakeLists.txt
sed -i 's|/lib|%{_libdir}|' cmake/translation-generate.cmake
sed -i 's|DDE;||' src/deepin-terminal.desktop

%build
export CMAKE_POLICY_VERSION_MINIMUM=3.5
%cmake -GNinja -DQT_VERSION_MAJOR=6 -DDTK_VERSION_MAJOR=6 \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install
# The bundled terminalwidget is linked statically, so its development files
# are not needed.  Keep %{_datadir}/terminalwidget6/ though: the color schemes
# and keyboard layouts in it are loaded at run time from that hard-coded path.
rm -r %{buildroot}%{_includedir}/terminalwidget6/ \
      %{buildroot}%{_libdir}/libterminalwidget6.a \
      %{buildroot}%{_libdir}/cmake/terminalwidget6/ \
      %{buildroot}%{_libdir}/pkgconfig/terminalwidget6.pc

%files
%license LICENSE
%doc README.md
%{_bindir}/deepin-terminal
%{_datadir}/applications/deepin-terminal.desktop
%{_datadir}/deepin-terminal/
%{_datadir}/terminalwidget6/
%{_datadir}/deepin-manual/manual-assets/application/deepin-terminal/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/org.deepin.terminal.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/org.deepin.terminal.json
%{_datadir}/dsg/configs/org.deepin.terminal/
%{_datadir}/icons/hicolor/scalable/apps/deepin-terminal.svg

%changelog
* Tue Dec 29 2026 jhenrique09 <22119113+jhenrique09@users.noreply.github.com> - 6.5.43-4
- Ship the terminalwidget color schemes and keyboard layouts, so that the
  selected theme is applied instead of the built-in black-on-white fallback.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -O2.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-1
- Update to 6.5.43.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.42-3
- Add cmake(Qt6CorePrivate), required by Qt6 private components.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.42-2
- Use Fedora's pkgconfig(libutf8proc) name.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.5.42-1
- Initial Fedora package.
