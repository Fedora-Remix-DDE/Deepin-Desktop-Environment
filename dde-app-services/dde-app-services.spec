# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-app-services
Version:        1.0.48
Release:        3%{?dist}
Summary:        DConfig service and tools for DDE
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-app-services
Source0:        %{url}/archive/%{version}/dde-app-services-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  pkgconfig(libsystemd)

%description
dde-app-services provides the DConfig configuration daemon, the dde-dconfig
command line tool and the DConfig editor.

%prep
%autosetup -n dde-app-services-%{version} -p1

%build
%cmake -GNinja -DDTK_VERSION=6 -DBUILD_DOCS=OFF -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-dconfig
%{_bindir}/dde-dconfig-daemon
%{_bindir}/dde-dconfig-editor
%{_datadir}/dbus-1/interfaces/org.desktopspec.ConfigManager*.xml
%{_datadir}/dbus-1/system.d/org.desktopspec.ConfigManager.conf
%{_datadir}/dbus-1/system-services/org.desktopspec.ConfigManager.service
%{_unitdir}/dde-dconfig-daemon.service
%{_datadir}/dde-dconfig/
%{_datadir}/dde-dconfig-editor/
%{_datadir}/dsg/configs/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/dde-dconfig-daemon.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/dde-dconfig-daemon.json
%{_datadir}/bash-completion/completions/dde-dconfig
%{_datadir}/zsh/vendor-completions/_dde-dconfig

%post
%systemd_post dde-dconfig-daemon.service

%preun
%systemd_preun dde-dconfig-daemon.service

%postun
%systemd_postun_with_restart dde-dconfig-daemon.service

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 1.0.48-3
- Build with Clang, -O3, ThinLTO and ld.lld.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 1.0.48-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 1.0.48-1
- Update to 1.0.48.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 1.0.47-2
- Add the missing Dtk6Widget build dependency.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 1.0.47-1
- Initial Fedora package.
