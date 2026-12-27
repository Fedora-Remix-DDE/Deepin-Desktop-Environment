# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-calculator
Version:        6.6.1
Release:        2%{?dist}
Summary:        Calculator for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/deepin-calculator
Source0:        %{url}/archive/%{version}/deepin-calculator-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Xml)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  mpfr-devel
BuildRequires:  gmp-devel

Requires:       deepin-qt6integration
Requires:       dtk6widget
Requires:       hicolor-icon-theme
Recommends:     deepin-manual

%description
Deepin Calculator is a simple and easy-to-use desktop calculator.  It
supports addition, subtraction, multiplication and division with
keyboard input, symbolic fault-tolerant calculations and scientific
mode.

%prep
%autosetup -n deepin-calculator-%{version} -p1

%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DBUILD_TESTING=OFF \
  -DCMAKE_SAFETYTEST_ARG=CMAKE_SAFETYTEST_ARG_OFF \
  -DVERSION=%{version} \
  -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir} \
  -DCMAKE_C_FLAGS_RELWITHDEBINFO:STRING="-DNDEBUG %{build_cflags} -g" \
  -DCMAKE_CXX_FLAGS_RELWITHDEBINFO:STRING="-DNDEBUG %{build_cxxflags} -g"
%cmake_build

%install
%cmake_install
rm -f %{buildroot}%{_datadir}/deepin-manual/manual-assets/application/deepin-calculator/calculator/.DS_Store

%files
%license LICENSE
%doc README.md
%{_bindir}/deepin-calculator
%{_datadir}/applications/deepin-calculator.desktop
%{_datadir}/dbus-1/services/com.deepin.Calculator.service
%{_datadir}/icons/hicolor/scalable/apps/deepin-calculator.svg
%{_datadir}/deepin-calculator/
%{_datadir}/deepin-manual/manual-assets/application/deepin-calculator/
%{_datadir}/dsg/configs/org.deepin.calculator/

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.6.1-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Override RelWithDebInfo flags so the final optimization level is -O3.
* Tue Dec 15 2026 mozixun <mozixun@fedoraproject.org> - 6.6.1-1
- Initial Fedora package based on the 6.6.1 upstream tag.
