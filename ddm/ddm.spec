# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           ddm
Version:        0.5.1
Release:        4%{?dist}
Summary:        Deepin Display Manager
License:        GPL-2.0-or-later
URL:            https://github.com/linuxdeepin/ddm
Source0:        %{url}/archive/%{version}/ddm-%{version}.tar.gz
Source1:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/90-ddm.preset
Source2:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/ddm.pam
Source3:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/ddm-autologin.pam
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/01-fedora-kmscon-conflict.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/02-ddm-session-lifecycle.patch
Patch2:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/03-restart-treeland-on-logout.patch
Patch3:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/ddm/04-event-driven-shutdown-state.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Tools)
BuildRequires:  cmake(TreelandProtocols) >= 0.5.3
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(xau)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  systemd-devel
BuildRequires:  pam-devel
BuildRequires:  libXau-devel
BuildRequires:  wayland-devel

Requires:       accountsservice
Requires:       dde-seatd
Requires:       systemd
Requires:       systemd-pam
Requires:       pam
Requires:       ddm-selinux
Provides:       service(graphical-login)

%description
DDM is the Deepin Display Manager, a Wayland greeter and session manager used
with the Treeland compositor.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n ddm-%{version} -p1

%build
%cmake -GNinja -DBUILD_MAN_PAGES=OFF -DWERROR=OFF -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
install -Dm644 %{SOURCE1} %{buildroot}%{_presetdir}/90-ddm.preset
install -Dm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/pam.d/ddm
install -Dm644 %{SOURCE3} %{buildroot}%{_sysconfdir}/pam.d/ddm-autologin

%post
%systemd_post ddm.service

%preun
%systemd_preun ddm.service

# No %postun restart: DDM is the running display manager.  Replacing the
# binary is sufficient; restarting it would tear down the current Treeland
# session.  This matches ddm's debian/rules, which installs no systemd/init
# upgrade scripts.

%files
%license LICENSES/
%doc README.md
%{_bindir}/ddm
%{_libexecdir}/ddm-helper
%{_unitdir}/ddm.service
%{_presetdir}/90-ddm.preset
%{_sysusersdir}/dde.conf
%{_tmpfilesdir}/ddm.conf
%config(noreplace) %{_sysconfdir}/pam.d/ddm
%config(noreplace) %{_sysconfdir}/pam.d/ddm-autologin
%config(noreplace) %{_sysconfdir}/dbus-1/system.d/org.freedesktop.DisplayManager.conf
%config(noreplace) %{_sysconfdir}/dbus-1/system.d/org.deepin.DisplayManager.conf
%{_datadir}/ddm/
%{_datadir}/dsg/configs/org.deepin.dde.ddm/
%{_libdir}/libddm-common.so.0*

%files devel
%{_includedir}/ddm/
%{_libdir}/libddm-common.so
%{_libdir}/cmake/DDM/

%changelog
* Fri Jan 01 2027 mozixun <mozixun@fedoraproject.org> - 0.5.1-4
- Force-stop treeland.service as soon as shutdown is accepted by logind
  (after DDM's own PowerOff/Reboot request succeeds, or when the logind
  PrepareForShutdown signal arrives). Queue StopUnit first so Restart=on-failure
  cannot restart it, then KillUnit(all, SIGKILL) the whole unit cgroup so the
  compositor, Xwayland and wallpaper factory cannot keep the shutdown path
  starved or hold DRM/VT state while systemd stops user services. dde-seatd's
  pidfd cleanup then restores the text console before shutdown messages.

* Fri Jan 01 2027 mozixun <mozixun@fedoraproject.org> - 0.5.1-3
- Track shutdown asynchronously from logind's PrepareForShutdown signal and
  mark shutdown locally after DDM's own PowerOff/Reboot request succeeds.
  Remove the synchronous systemd/logind property queries from
  systemIsShuttingDown(), which could block DDM's session-finished handler in
  the middle of the shutdown transaction.
- This keeps the logout/restart teardown and grouped-VT destruction disabled
  during shutdown without blocking or relying on the transient
  PreparingForShutdown property.

* Thu Dec 31 2026 mozixun <mozixun@fedoraproject.org> - 0.5.1-2
- Leave grouped VT destruction to dde-seatd while the system is shutting
  down. DDM previously destroyed the active grouped VT as soon as the user
  session ended, while treeland.service was still running, switching the
  VT back to text mode and flashing fbcon before Treeland repainted the
  lock/greeter screen.

* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 0.5.1-1
- Update to 0.5.1: helper shutdown/SIGHUP cleanup, asynchronous seatd
  control socket reconnect, pidfd session signaling, and stop DDM after
  Treeland during shutdown.
- Refresh 01-fedora-kmscon-conflict.patch for the new Before=treeland
  unit context; keep the session lifecycle patches.
- Disable upstream tests in the package build.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-21
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 18 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-20
- Provide service(graphical-login) so Anaconda discovers DDM as the
  graphical login manager and sets graphical.target.
- Use raw URLs for the remaining local patches so COPR can build the
  online spec directly.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-19
- Rebuild against Qt 6.12.

* Tue Dec 08 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-18
- Add per-UID logout teardown for multi-user sessions.  Every Treeland
  session now terminates only its own logind session and user@UID.service;
  the shared Treeland compositor is stopped/restarted only when no other
  opened Treeland session remains.
- Keep per-user teardown state, block only the logging-out UID, skip its VT
  in SeatManager, and do not send its stale UserLoggedIn state to a new
  greeter.

* Tue Dec 08 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-17
- Fix the black screen after logout.  dde-seatd only broadcasts VT changes
  while a libseat client (Treeland) is attached; after Treeland was stopped,
  a requested switch back to the greeter VT produced no vtChanged event and
  DDM never started Treeland again.
- Query the real active VT and poll it while starting Treeland, in addition
  to the vtChanged signal.

* Tue Dec 08 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-16
- Fix the DDM session lifecycle underlying the logout regressions:
  findUserByVt() no longer treats an unknown VT as the greeter, the DDM
  socket server starts before Treeland, and unlock() no longer reports a
  correct password as failed when the active session has already gone.
- On logout, stop Treeland first so the old compositor cannot paint its
  greeter, then terminate the session and all user processes, wait for
  user@UID.service to disappear, reset the Treeland start limit, and start
  a fresh compositor on the greeter VT.  Ignore VT-driven session switches
  during this transition.

* Tue Dec 08 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-15
- Fully tear down the old user before restarting Treeland.  TerminateSession()
  starts DDE's ordered shutdown, then DDM escalates to TerminateUser(),
  KillUser(SIGKILL) and StopUnit("user@UID.service") until the old logind
  session and user manager are really gone.
- Only after that confirmation destroy the old grouped VT and restart
  treeland.service.  The greeter therefore cannot appear while the old user
  manager is still active, which fixes the false "password is incorrect"
  error after logout.
- Ignore login/autologin during teardown and restart instead of sending
  loginFailed(), since no authentication has been attempted.

* Tue Dec 08 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-14
- Restore the immediate Treeland restart after the last Treeland session.
  The previous revision made the greeter wait for user@UID.service, so a slow
  or stuck user manager could leave the display without a compositor for 30
  seconds or indefinitely.
- Keep the login race fix by blocking only new logins for the UID that just
  logged out until its old logind session and user@UID.service are gone.
  Other users are not blocked.
- Use TerminateSession() as the primary logout path again so DDE's
  dde-session-shutdown.target performs the ordered user-service stop.  Retry
  and fail over the Treeland restart instead of waiting for the user manager.

* Tue Dec 08 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-13
- Keep logins blocked until the old user@UID.service has really exited.
  The previous 15-second timeout restarted the greeter while the user manager
  could still be processing replace-irreversibly stop jobs; the next session
  was then attached to that manager and dde-session.target was rejected.
- Escalate to StopUnit() and SIGKILL if the user manager does not exit, and
  use a 30-second greeter fallback that still rejects login and autologin
  until user@UID.service is gone.

* Mon Dec 07 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-12
- Wait for the systemd user manager to exit before restarting Treeland.
  TerminateSession() only kills the logind session scope; dde-shell and the
  other DDE services run under user@UID.service, so the next login could race
  with the old stop jobs and fail to start dde-session.target.  Terminate the
  whole user for the last single-mode Treeland session, block new logins
  during teardown, and only then switch to the greeter VT and restart
  treeland.service.
- Skip the teardown wait and Treeland restart during system shutdown.

* Sun Dec 06 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-11
- Do not restart ddm.service during package upgrades.  Restarting the
  display manager tears down the running Treeland session; the new
  binary takes effect at the next boot or manual service restart.  This
  matches ddm's debian/rules, which disables the systemd/init upgrade
  scripts.

* Sun Dec 06 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-10
- Restart the global Treeland compositor after the last Treeland user
  session ends, instead of leaving the renderer running in the greeter
  session.  Switch to the greeter VT first and keep the DDM socket alive
  so the new Treeland reconnects and receives ShowGreeter.

* Fri Nov 27 2026 Fedora DDE Remix contributors - 0.5.0-9
- Require the seat daemon used by ddm.service.
- Order against and conflict with kmscon on DDM's configured initial VT.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-8
- Move the SELinux policy into the independent ddm-selinux package and use
  an unversioned dependency in both directions.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-7
- Move the DDE /usr/lib/deepin-daemon and /usr/lib/deepin-api contexts into
  the dedicated dde-daemon-selinux and dde-api-selinux packages.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-6
- Install a Fedora PAM stack with pam_selinux, password-auth/system-auth,
  pam_loginuid and pam_namespace so DDM logins get the correct user domain.
- Add ddm-selinux, mapping DDM onto the existing xdm_t SELinux domain and
  labelling /run/ddm and /var/lib/ddm with xdm_var_run_t/xdm_var_lib_t.
- Allow xdm_t to use dde-seatd/Treeland sockets under /run, label
  treeland.service as xdm_unit_file_t, and label the DDE daemons in
  /usr/lib/deepin-daemon and /usr/lib/deepin-api as bin_t.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-5
- Require pkgconfig(systemd); systemd.pc lives in the systemd package and
  supplies the install directory variables.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-4
- Use a raw URL for the systemd preset so COPR spec builds work.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-3
- Enable ddm.service from the ddm package preset.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-2
- Require systemd-pam for pam_systemd.so.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 0.5.0-1
- Initial Fedora package.
