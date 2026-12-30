# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-application-manager
Version:        6.3.3
Release:        1%{?dist}
Summary:        Application manager for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-application-manager
Source0:        %{url}/archive/%{version}/dde-application-manager-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Dtk6Core) >= 6.7.56
BuildRequires:  cmake(TreelandProtocols) >= 0.9.0
BuildRequires:  dde-api-devel

Requires:       dde-daemon
Requires:       glib2

%description
dde-application-manager implements the org.desktopspec application manager
D-Bus interfaces used by the DDE shell, dock and launcher.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the DDEApplicationManager CMake configuration.

%prep
%autosetup -n dde-application-manager-%{version} -p1

%build
%cmake -GNinja -DBUILD_TESTING=OFF -DBUILD_EXAMPLES=OFF
%cmake_build

%install
%cmake_install
# Debian-only update hook.
rm -rf %{buildroot}%{_sysconfdir}/dpkg %{buildroot}%{_prefix}/etc/dpkg
rm -f  %{buildroot}%{_libexecdir}/dde-application-manager/debFix.sh
rm -f  %{buildroot}%{_datadir}/deepin/dde-application-manager/hooks.d/2-debFix.json

%post
%systemd_post org.desktopspec.ApplicationUpdateNotifier1.service

%preun
%systemd_preun org.desktopspec.ApplicationUpdateNotifier1.service

%postun
%systemd_postun_with_restart org.desktopspec.ApplicationUpdateNotifier1.service

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-application-manager
%{_bindir}/dde-am
%{_bindir}/app-identifier
%{_libexecdir}/deepin/application-manager/
%{_unitdir}/org.desktopspec.ApplicationUpdateNotifier1.service
%{_userunitdir}/org.desktopspec.ApplicationManager1.service
%{_userunitdir}/dde-autostart.service
%{_userunitdir}/dde-autostart@quick-login.service
%{_userunitdir}/dde-session-pre.target.wants/org.desktopspec.ApplicationManager1.service
%{_userunitdir}/dde-session.target.wants/dde-autostart.service
%{_userunitdir}/app-DDE-.service.d/override.conf
%{_datadir}/dbus-1/system-services/org.desktopspec.ApplicationUpdateNotifier1.service
%{_datadir}/dbus-1/system.d/org.desktopspec.ApplicationUpdateNotifier1.conf
%{_datadir}/dbus-1/services/org.desktopspec.ApplicationManager1.service
%{_datadir}/dde-application-manager/
%{_datadir}/deepin/dde-application-manager/
%{_datadir}/dsg/configs/org.deepin.dde.application-manager/
%{_datadir}/bash-completion/completions/dde-am

%files devel
%{_libdir}/cmake/DDEApplicationManager/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3: register the ObjectInterfaceMap D-Bus alias name
  for Qt 6 so Identify no longer returns UnknownMethod.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.
- Require TreelandProtocols 0.9.0 for the new activation-token protocol.
- Require dtkcore 6.7.56 for the DConfig subpaths API used by the session
  override discovery.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Require dde-api-devel directly instead of cmake(DDEAPI).

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Require Qt6CorePrivate, pulled in by Qt6WaylandClientPrivate.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
