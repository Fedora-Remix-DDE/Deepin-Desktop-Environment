# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-session
Version:        6.3.3
Release:        2%{?dist}
Summary:        DDE session manager and session targets
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-session
Source0:        %{url}/archive/%{version}/dde-session-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Tools)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(libcap-ng)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xfixes)

Requires:       dde-daemon
Requires:       dde-application-manager
Requires:       dde-shell
Requires:       dde-polkit-agent

%description
dde-session provides the DDE session manager, session targets and the small
helper binaries used during login and logout.

%prep
%autosetup -n dde-session-%{version} -p1

%build
%cmake -GNinja
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-session
%{_bindir}/dde-quick-login
%{_bindir}/dde-keyring-checker
%{_bindir}/dde-version-checker
%{_bindir}/dde-xsettings-checker
%{_bindir}/dde-oom-score-adj
%{_libexecdir}/dde-session-ctl
%{_libexecdir}/deepin/dde-session
%{_libexecdir}/deepin/dde-session-loader-wrapper
%{_datadir}/dbus-1/services/org.deepin.dde.Session1.service
%{_datadir}/xsessions/deepin.desktop
%{_datadir}/dsg/configs/org.deepin.dde.session/
%config(noreplace) %{_sysconfdir}/X11/Xsession.d/00deepin-dde-env
%config(noreplace) %{_sysconfdir}/X11/Xsession.d/01deepin-profile
%config(noreplace) %{_sysconfdir}/X11/Xsession.d/97deepin-keyring-wb
%config(noreplace) %{_sysconfdir}/profile.d/deepin-xdg-dir.sh
%config(noreplace) %{_sysconfdir}/xdg/autostart/dde-oom-score-adj.desktop
%{_userunitdir}/dde-session*.target
%{_userunitdir}/dde-session*.service
%{_userunitdir}/dde-session*.target.wants/
%{_userunitdir}/dde-session-shutdown.target.d/
%{_userunitdir}/dde-quick-login@x11.service
%{_userunitdir}/dde-keyring*.service
%{_userunitdir}/dde-lock.service
%{_userunitdir}/dde-polkit-agent.service
%{_userunitdir}/dde-shell@DDE.service
%{_userunitdir}/dde-shell-plugin@org.deepin.ds.desktop.service
%{_userunitdir}/dde-version-checker*.service
%{_userunitdir}/dde-xsettings-checker.service

%post
%systemd_user_post dde-session-manager.service

%preun
%systemd_user_preun dde-session-manager.service

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-2
- Do not mark dde-session-manager.service for restart on upgrade.
  The unit sets RefuseManualStart=yes/RefuseManualStop=yes, so systemd
  rejected the marked restart job during enqueue-marked and logged
  "Failed to enqueue some jobs ... Invalid argument". The unit is
  static and dependency-started; let the systemd file trigger reload
  its definition without enqueuing a restart job.

* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3.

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

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
