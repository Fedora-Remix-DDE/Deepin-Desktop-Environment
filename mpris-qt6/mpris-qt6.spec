# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           mpris-qt6
Version:        1.0.0.1
Release:        3%{?dist}
Summary:        Qt 6 MPRIS interface and adaptor library
License:        LGPL-2.1-or-later
URL:            https://github.com/deepin-community/qt6mpris
Source0:        %{url}/archive/refs/tags/%{version}-1deepin2/qt6mpris-%{version}-1deepin2.tar.gz

BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  make
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
mpris-qt6 implements the MPRIS 2 D-Bus media player interface and adaptor
for Qt 6.  It provides the MprisPlayer, MprisController and MprisManager
classes, plus the org.nemomobile.mpris QML module.

%package        devel
Summary:        Development files for mpris-qt6
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Headers, CMake/qmake feature files and pkg-config metadata for mpris-qt6.

%prep
%autosetup -n qt6mpris-%{version}-1deepin2 -p1

%build
export QMAKESPEC=linux-clang
%qmake_qt6 VERSION=%{version}
%make_build

%install
%make_install INSTALL_ROOT=%{buildroot}

%files
%license COPYING
%{_libdir}/libmpris-qt6.so.*
%{_libdir}/qt6/qml/org/nemomobile/mpris/
%{_libdir}/qt6/mkspecs/features/mpris-qt6.prf

%files devel
%{_libdir}/libmpris-qt6.so
%{_libdir}/pkgconfig/mpris-qt6.pc
%{_includedir}/qt6/MprisQt/

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 1.0.0.1-3
- Build with Clang, -O3, ThinLTO and ld.lld using the linux-clang qmake mkspec.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 1.0.0.1-2
- Rebuild against Qt 6.12.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 1.0.0.1-1
- Initial Fedora package for deepin-music.
