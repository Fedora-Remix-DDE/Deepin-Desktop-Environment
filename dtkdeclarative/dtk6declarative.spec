# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global srcname dtkdeclarative

Name:           dtk6declarative
Version:        6.7.58
Release:        1%{?dist}
Summary:        Deepin widget development toolkit based on QtQuick/QtQml
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dtkdeclarative
Source0:        %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dtkdeclarative/01-qt611-palette.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6ShaderTools)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6ToolsTools)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6QmlPrivate)
BuildRequires:  cmake(Qt6QuickPrivate)
BuildRequires:  cmake(Qt6QuickControls2Private)
BuildRequires:  cmake(Dtk6Core) >= %{version}
BuildRequires:  cmake(Dtk6Gui) >= %{version}
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  doxygen

%description
dtkdeclarative is a widget development toolkit based on QtQuick/QtQml, a
substitute for dtkwidget.  It covers the existing QML widgets and adds DTK
visual effects and color schemes.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       dtkcommon-devel%{_isa}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n %{srcname}-%{version} -p1

%build
%cmake -GNinja -DDTK5=OFF \
  -DINCLUDE_INSTALL_DIR=%{_includedir}/dtk6/DDeclarative \
  -DQCH_INSTALL_DESTINATION=%{_qt6_docdir} \
  -DDTK_VERSION=%{version} \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libdtk6declarative.so.6*
%dir %{_libdir}/dtk6/DDeclarative
%{_libdir}/dtk6/DDeclarative/dtk6-exhibition
%{_qt6_qmldir}/Chameleon/
%{_qt6_qmldir}/org/deepin/dtk/
%{_datadir}/dtk6/DDeclarative/translations/

%files devel
%dir %{_includedir}/dtk6
%{_includedir}/dtk6/DDeclarative/
%{_libdir}/cmake/Dtk6Declarative/
%{_libdir}/pkgconfig/dtk6declarative.pc
%{_libdir}/libdtk6declarative.so
%{_qt6_archdatadir}/mkspecs/modules/*.pri
%{_qt6_docdir}/dtkdeclarative.qch
%{_datadir}/qtcreator/templates/wizards/projects/qml6-app-template/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.7.58-1
- Update to 6.7.58: HighlightPanel is a Control, Popup/ToolTip follow
  the host window palette, and translations are updated.
- Keep 01-qt611-palette.patch (applies cleanly).

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -Ofast.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-1
- Update to 6.7.57.
- Keep the Qt 6.11 QML palette fix; the upstream 6.7.57 change is a
  separate DXCB popup focus fix.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-3
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-2
- Rebuild against the 6.7.56 dtkcore/dtkgui release commits and restore the
  matching >= 6.7.56 build floor.  The 6.7.56-1 package was built against
  6.7.55 because upstream had not tagged core/gui yet.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-1
- Update to 6.7.56.
- Relax the Dtk6Core/Dtk6Gui build floor to 6.7.55: those modules have
  no 6.7.56 release and this version does not require new API.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.7.55-1
- Update to 6.7.55.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-2
- Fix the QML DTK.makeIconPalette() crash with Qt 6.11.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-1
- Initial Fedora package (DTK 6.7.54, Qt 6 only).
