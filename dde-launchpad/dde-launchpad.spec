# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit d9f245eb275cd16b256207fd812642829a511e23
%global shortcommit d9f245e

Name:           dde-launchpad
Version:        6.3.3
Release:        1.20261230git%{shortcommit}%{?dist}
Summary:        Application launcher for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/Fedora-Remix-DDE/dde-launchpad-enhanced
Source0:        %{url}/archive/%{commit}/dde-launchpad-enhanced-%{commit}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(DDEShell)
BuildRequires:  cmake(AppStreamQt)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gio-unix-2.0)

Requires:       dde-shell
Requires:       dde-application-manager
Requires:       appstream

%description
dde-launchpad provides the full-screen application launcher and the dock
launcher applet for DDE.

%prep
%autosetup -n dde-launchpad-enhanced-%{commit} -p1

%build
%cmake -GNinja -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/launchpadcommon.so
%{_libdir}/dde-shell/org.deepin.ds.dock.launcherapplet.so
%{_datadir}/dde-shell/org.deepin.ds.dock.launcherapplet/
%{_datadir}/dsg/configs/dde-launchpad/
%{_datadir}/dsg/configs/org.deepin.dde.shell/org.deepin.ds.launchpad.json
%{_datadir}/metainfo/org.deepin.dde.shell.launchpad.appdata.xml
%{_datadir}/deepin-debug-config/deepin-debug-config.d/org.deepin.dde.launchpad.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/org.deepin.dde.launchpad.json

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1.20261230gitd9f245e
- Update to 6.3.3 and rebase the fullscreen snapshot fix onto upstream
  6.3.3 (778b3b20); pin d9f245e. Upstream 6.3.3 includes the GIO app
  info resource leak fix and windowed-mode layout fixes.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2.20261225git8fe6775
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1.20261225git8fe6775
- Update to 6.3.2.
- Rebase the fullscreen snapshot paging fix from f5becd3 onto upstream
  6.3.2 (debfe1d) and pin commit 8fe6775.

* Wed Dec 23 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-2.20261223gitf5becd3
- Use Fedora fork commit f5becd3.
- Slide cached fullscreen page snapshots instead of moving live QML pages.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Add Qt6GuiPrivate/Qt6CorePrivate.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
