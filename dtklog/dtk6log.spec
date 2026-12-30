# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global srcname dtklog

Name:           dtk6log
Version:        6.7.58
Release:        1%{?dist}
Summary:        Simple, convenient and thread-safe logger for Qt-based C++ apps
License:        LGPL-2.1-or-later
URL:            https://github.com/linuxdeepin/dtklog
Source0:        %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(spdlog)
BuildRequires:  pkgconfig(libsystemd)

%description
%{summary}.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n %{srcname}-%{version} -p1 -C

%build
%cmake -GNinja -DDTK5=OFF -DBUILD_WITH_SYSTEMD=ON
%cmake_build

%install
%cmake_install

%files
%license LICENSE.LGPL
%doc README.md
%{_libdir}/libdtk6log.so.0*

%files devel
%{_libdir}/libdtk6log.so
%{_includedir}/dtk6/DLog/
%{_libdir}/cmake/Dtk6Log/
%{_libdir}/pkgconfig/dtk6log.pc
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_dtklog.pri

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.7.58-1
- Update to 6.7.58: remove the thread-local appender state that could
  corrupt the heap during static-destructor logging at exit.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-2
- Build with Clang, -O3, ThinLTO and ld.lld.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-1
- Update to 6.7.57.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-1
- Update to 6.7.56.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.7.55-1
- Update to 6.7.55.
* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-1
- Initial Fedora package (DTK 6.7.54, Qt 6 only).
