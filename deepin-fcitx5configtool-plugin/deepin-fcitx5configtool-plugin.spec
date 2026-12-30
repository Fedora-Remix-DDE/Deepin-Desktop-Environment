# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-fcitx5configtool-plugin
Version:        6.1.1
Release:        1%{?dist}
Summary:        Fcitx5 input method configuration plugin for DDE Control Center
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://github.com/linuxdeepin/deepin-fcitx5configtool-plugin
Source0:        %{url}/archive/%{version}/deepin-fcitx5configtool-plugin-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-fcitx5configtool-plugin/01-fedora-cxx20.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  gettext
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(DdeControlCenter)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Fcitx5Core)
BuildRequires:  cmake(Fcitx5Config)
BuildRequires:  cmake(Fcitx5Utils)
BuildRequires:  cmake(Fcitx5Qt6DBusAddons)
BuildRequires:  cmake(Fcitx5Qt6WidgetsAddons)
BuildRequires:  cmake(PolkitQt6-1)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(icu-i18n)

Requires:       dde-control-center
Requires:       fcitx5
Requires:       fcitx5-qt
Requires:       fcitx5-qt-qt6gui
Requires:       qt6-qtdeclarative
Requires:       xkeyboard-config

%description
This package adds the Fcitx5 input method configuration page to the Deepin
Control Center.

%prep
%autosetup -n deepin-fcitx5configtool-plugin-%{version} -p1

%build
%cmake -GNinja \
  -DBUILD_UOS=OFF \
  -DENABLE_TEST=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSES/
%doc README.md
%{_libdir}/dde-control-center/plugins_v1.1/fcitx5configtool/
%{_libexecdir}/dcc-fcitx5configtool-exec
%{_bindir}/fcitx5-helper
%config(noreplace) %{_sysconfdir}/xdg/autostart/fcitx5-helper.desktop
%{_datadir}/dde-control-center/translations/v1.1/fcitx5configtool_*.qm
%{_datadir}/dcc-fcitx5configtool-exec/translations/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.1.1-1
- Update to 6.1.1: wait for desktop autostart before restarting fcitx5
  and add pluginmeta.json for dde-control-center 6.2.3+.
- 01-fedora-cxx20.patch still applies.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.1.0-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 for all targets.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.1.0-1
- Update to 6.1.0, the upstream Qt 6 and DCC v1.1 rewrite.
- Drop the obsolete kbd-layout-viewer6 files and the gettext .mo catalog;
  the new helper installs its own QM catalogs under
  /usr/share/dcc-fcitx5configtool-exec/translations.
- Refresh 01-fedora-cxx20.patch: the restructured helper inherits the C++20
  standard and Fcitx5 Utils include from src/CMakeLists.txt, and the patch
  now appends to CMAKE_CXX_FLAGS instead of replacing Fedora's flags.
- Remove build dependencies that the rewrite no longer uses (ECM, KF6
  item/widgets addons, XKB file/X11/iso-codes development files).
- Require fcitx5-qt-qt6gui for the GUI wrapper, qt6-qtdeclarative for the
  QtQuick Dialogs/Qt.labs.platform QML modules, and xkeyboard-config for
  the runtime layout XML data.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.0.43-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.0.43-1
- Update to 6.0.43.
* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.0.41-1
- Initial Fedora package; build against Fedora fcitx5 5.1.23.
