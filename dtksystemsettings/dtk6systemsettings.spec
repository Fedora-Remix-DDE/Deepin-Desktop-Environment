# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global srcname dtksystemsettings

Name:           dtk6systemsettings
Version:        6.6.22
Release:        3%{?dist}
Summary:        Deepin Tool Kit system settings library
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dtksystemsettings
Source0:        %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Dtk6Core) >= %{version}
BuildRequires:  doxygen

%description
Deepin Tool Kit system settings library.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n %{srcname}-%{version} -p1

%build
%cmake -GNinja -DDTK5=OFF -DBUILD_DOCS=OFF -DBUILD_EXAMPLES=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libdtk6systemsettings.so.6*

%files devel
%{_libdir}/libdtk6systemsettings.so
%{_includedir}/dtk6/DSystemSettings/
%{_libdir}/cmake/Dtk6SystemSettings/
%{_libdir}/pkgconfig/dtk6systemsettings.pc
%{_libdir}/qt6/qt_lib_dtk6systemsettings.pri

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.6.22-3
- Build with Clang, -O3, ThinLTO and ld.lld.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.6.22-2
- Rebuild against Qt 6.12.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.6.22-1
- Initial Fedora package (DTK 6.6.22, Qt 6 only).
