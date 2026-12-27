# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           gio-qt
Version:        0.0.16
Release:        3%{?dist}
Summary:        GIO wrapper for Qt
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/gio-qt
Source0:        %{url}/archive/%{version}/gio-qt-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  qt5-qtbase-devel
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(giomm-2.4)
BuildRequires:  glibmm24-devel

%description
gio-qt is a GIO wrapper for Qt, used by DDE clipboard and file manager
integration.

%package        qt6
Summary:        Qt 6 build of %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    qt6
This package contains the Qt 6 build of gio-qt.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-qt6%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n gio-qt-%{version} -p1

%build
%cmake -GNinja -DBUILD_TESTS=OFF -DBUILD_UTILS=OFF -DBUILD_DOCS=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libgio-qt.so.0*

%files qt6
%{_libdir}/libgio-qt6.so.0*

%files devel
%{_includedir}/gio-qt/
%{_libdir}/libgio-qt.so
%{_libdir}/libgio-qt6.so
%{_libdir}/pkgconfig/gio-qt.pc
%{_libdir}/pkgconfig/gio-qt6.pc

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 0.0.16-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Restore the distribution compiler flags after upstream's CMAKE_CXX_FLAGS override.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 0.0.16-2
- Rebuild against Qt 6.12.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 0.0.16-1
- Initial Fedora package.
