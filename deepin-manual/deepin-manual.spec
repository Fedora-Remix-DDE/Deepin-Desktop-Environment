# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-manual
Version:        6.5.61
Release:        2%{?dist}
Summary:        User guides for the Deepin desktop environment and applications

License:        GPL-3.0-or-later AND LGPL-3.0-or-later AND CC-BY-4.0 AND CC0-1.0 AND BSD-3-Clause AND MIT
URL:            https://github.com/linuxdeepin/deepin-manual
Source0:        %{url}/archive/%{version}/deepin-manual-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Sql)
BuildRequires:  cmake(Qt6WebChannel)
BuildRequires:  cmake(Qt6WebEngineWidgets)
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  pkgconfig(systemd)

Requires:       hicolor-icon-theme
Requires:       qt6-qtwebengine

%description
Deepin Manual provides the user guide for the Deepin desktop environment
and the manuals of the installed Deepin applications.  It ships the dman
viewer, the dmanHelper search service, the web front-end, system manuals,
translations and D-Bus/systemd user service definitions.

%prep
%autosetup -n deepin-manual-%{version} -p1

%build
export CMAKE_POLICY_VERSION_MINIMUM=3.5
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DVERSION=%{version} \
  -DOPT_BUILD_UT=OFF \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE LICENSES/GPL-3.0-or-later.txt LICENSES/LGPL-3.0-or-later.txt LICENSES/CC-BY-4.0.txt LICENSES/CC0-1.0.txt LICENSES/BSD-3-Clause.txt LICENSES/MIT.txt
%doc README.md
%{_bindir}/dman
%{_bindir}/dmanHelper
%{_datadir}/applications/deepin-manual.desktop
%{_datadir}/dbus-1/services/com.deepin.Manual.Open.service
%{_datadir}/dbus-1/services/com.deepin.Manual.Search.service
%{_datadir}/deepin-manual/
%{_datadir}/dsg/configs/org.deepin.manual/
%{_datadir}/icons/hicolor/scalable/apps/deepin-manual.svg
%{_datadir}/metainfo/org.deepin.manual.metainfo.xml
%{_userunitdir}/deepin-manual.service

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.5.61-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -O2.
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.61-1
- Initial Fedora package based on the 6.5.61 upstream tag.
