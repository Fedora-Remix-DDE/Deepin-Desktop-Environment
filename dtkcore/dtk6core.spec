# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global srcname dtkcore

Name:           dtk6core
Version:        6.7.58
Release:        1%{?dist}
Summary:        Deepin tool kit core modules
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dtkcore
Source0:        %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6Xml)
BuildRequires:  cmake(Qt6ToolsTools)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Dtk6Log)
BuildRequires:  cmake(DtkBuildHelper) >= %{version}
BuildRequires:  cmake(spdlog)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(uchardet)
BuildRequires:  pkgconfig(libsystemd)

Requires:       deepin-desktop-base

%description
Deepin tool kit core modules.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       dtkcommon-devel%{_isa}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n %{srcname}-%{version} -p1 -C
# Fedora does not provide /etc/os-version; deepin-desktop-base provides
# /etc/dde-version instead.
sed -i 's|/etc/os-version|/etc/dde-version|' src/dsysinfo.cpp

%build
%cmake -GNinja -DDTK5=OFF -DBUILD_WITH_SYSTEMD=ON
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libdtk6core.so.6*
%{_libexecdir}/dtk6/DCore/

%files devel
%{_libdir}/libdtk6core.so
%{_includedir}/dtk6/DCore/
%{_libdir}/cmake/Dtk6Core/
%{_libdir}/cmake/Dtk6CMake/
%{_libdir}/cmake/Dtk6DConfig/
%{_libdir}/cmake/Dtk6Tools/
%{_libdir}/pkgconfig/dtk6core.pc
%{_qt6_archdatadir}/mkspecs/modules/*.pri
%{_qt6_archdatadir}/mkspecs/features/*.prf

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.7.58-1
- Update to 6.7.58: restore the DCapFSFileEngine read-permission
  check on Qt >= 6.8 and fix Qt 6.12 unit tests.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-2
- Build with Clang, -O3, ThinLTO and ld.lld.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-1
- Update to 6.7.57 now that upstream has created the missing release tag.
- Switch the source archive back from the pinned 6.7.56 release commit to
  the normal version tag.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-3
- Build with BUILD_WITH_SYSTEMD=ON.  The spec already required libsystemd
  but never enabled the option, so DLogManager::registerJournalAppender()
  was a no-op and every qCDebug/qCInfo from DTK-based services was dropped.
  This is why Treeland's journal only contained the explicit
  sd_journal_send() renderer report.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-1
- Update to 6.7.56 from the upstream release commit 30a9c480; upstream has
- not created a 6.7.56 tag for this module.
- This brings the DConfig::subpaths()/subpathsChanged() API required by
- dde-application-manager 6.3.0.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.7.55-1
- Update to 6.7.55.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-2
- Do not require a 6.7.54 CMake version from dtk6log; upstream's CMake
  package version is 0.7.54.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-1
- Initial Fedora package (DTK 6.7.54, Qt 6 only).
