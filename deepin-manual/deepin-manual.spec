Name:           deepin-manual
Version:        6.5.61
Release:        1%{?dist}
Summary:        User guides for the Deepin desktop environment and applications

License:        GPL-3.0-or-later AND LGPL-3.0-or-later AND CC-BY-4.0 AND CC0-1.0 AND BSD-3-Clause AND MIT
URL:            https://github.com/linuxdeepin/deepin-manual
Source0:        %{url}/archive/%{version}/deepin-manual-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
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
  -DOPT_BUILD_UT=OFF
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
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.61-1
- Initial Fedora package based on the 6.5.61 upstream tag.
