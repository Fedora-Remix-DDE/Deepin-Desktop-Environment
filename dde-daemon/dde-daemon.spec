%global debug_package %{nil}

Name:           dde-daemon
Version:        6.3.3
Release:        1%{?dist}
Summary:        Daemon handling the DDE session settings
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-daemon
Source0:        %{url}/archive/%{version}/dde-daemon-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-daemon/01-skip-policy-regeneration.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-daemon/02-dde-api-6.3-wayland.patch
Patch2:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-daemon/03-bluetooth-headset-input.patch
Source1:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-daemon/90-dde-daemon.preset
Source2:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-daemon/bluetooth-autoswitch-off.conf

BuildRequires:  golang
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  gettext
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(ddcutil)
BuildRequires:  librsvg2-tools
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gdk-pixbuf-xlib-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libnl-3.0)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xi)

Requires:       deepin-desktop-base
Requires:       deepin-desktop-schemas
Requires:       dde-api
Requires:       deepin-power-control >= 2.0.1
# dde-session pulls in dde-daemon; depending back on it is unnecessary and
# creates a build-order cycle with dde-shell.
Recommends:     dde-polkit-agent
Requires:       gvfs
Requires:       bluez
Requires:       rfkill
Requires:       dde-daemon-selinux
Recommends:     lshw
Recommends:     iso-codes
Recommends:     mobile-broadband-provider-info

%description
dde-daemon handles session and system settings for the Deepin desktop
environment: accounts, audio, Bluetooth, display, input devices, power,
timedate, tray icons and related D-Bus services.

%prep
%autosetup -n dde-daemon-%{version} -p1

%build
for f in misc/polkit-action/*.policy.in; do cp "$f" "${f%.in}"; done
export GO111MODULE=on
export GOFLAGS="-mod=mod"
export GOPATH=%{_builddir}/gopath
%make_build BUILD_TAGS=noscheduler GOBUILD_OPTIONS=

%install
export GO111MODULE=on
export GOFLAGS="-mod=mod"
export GOPATH=%{_builddir}/gopath
%make_install BUILD_TAGS=noscheduler GOBUILD_OPTIONS=
install -Dm644 %{SOURCE1} %{buildroot}%{_presetdir}/90-dde-daemon.preset
install -Dm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/wireplumber/wireplumber.conf.d/bluetooth-autoswitch-off.conf
# The system daemon runs with ProtectSystem=strict.  Create the cache
# directories before it starts so the ReadWritePaths= bind mounts take
# effect; otherwise custom wallpapers and avatars cannot be written.
install -Dm644 debian/dde-daemon.tmpfiles %{buildroot}%{_tmpfilesdir}/dde-daemon.conf
mkdir -p %{buildroot}%{_unitdir} %{buildroot}%{_userunitdir}
mv %{buildroot}/lib/systemd/system/* %{buildroot}%{_unitdir}/ 2>/dev/null || :
mv %{buildroot}/lib/systemd/user/* %{buildroot}%{_userunitdir}/ 2>/dev/null || :

# Fedora does not use the Debian/Deepin GRUB helpers or LightDM.
rm -rf %{buildroot}%{_sysconfdir}/grub.d
rm -rf %{buildroot}%{_sysconfdir}/default/grub.d
rm -f  %{buildroot}%{_prefix}/lib/deepin-daemon/grub2
rm -f  %{buildroot}%{_datadir}/lightdm/lightdm.conf.d/60-deepin.conf
rm -f  %{buildroot}%{_unitdir}/deepin-grub2.service
# DDM/Treeland handles the greeter and locking; these LightDM-only helpers
# depend on a lightdm user that Fedora does not have.
rm -f  %{buildroot}%{_unitdir}/dde-lock-service.service
rm -f  %{buildroot}%{_unitdir}/dde-greeter-setter.service

%files
%license LICENSE
%doc README.md
%{_prefix}/lib/deepin-daemon/
%{_libexecdir}/deepin/dde-session-daemon
%{_libexecdir}/deepin/langselector
%{_datadir}/dde-daemon/
%{_datadir}/deepin/scheduler/
%{_datadir}/dde/
%{_datadir}/dbus-1/services/org.deepin.*.service
%{_datadir}/dbus-1/system-services/org.deepin.*.service
%{_datadir}/dbus-1/system.d/org.deepin.*.conf
%{_datadir}/polkit-1/actions/org.deepin.*.policy
%{_datadir}/polkit-1/rules.d/org.deepin.*.rules
%{_datadir}/dsg/configs/org.deepin.dde.daemon/
%{_datadir}/dsg/configs/org.deepin.dde.lightdm-deepin-greeter/
%{_datadir}/glib-2.0/schemas/com.deepin.dde.display.gschema.xml
%{_datadir}/icons/hicolor/
%{_datadir}/locale/*/LC_MESSAGES/dde-daemon.mo
%config(noreplace) %{_sysconfdir}/pam.d/deepin-auth-keyboard
%config(noreplace) %{_sysconfdir}/deepin/
%config(noreplace) %{_sysconfdir}/pulse/daemon.conf.d/
%dir %{_sysconfdir}/wireplumber/wireplumber.conf.d
%config(noreplace) %{_sysconfdir}/wireplumber/wireplumber.conf.d/bluetooth-autoswitch-off.conf
%{_unitdir}/dde-backlight-helper.service
%{_unitdir}/dde-system-daemon.service
%{_tmpfilesdir}/dde-daemon.conf
%{_presetdir}/90-dde-daemon.preset
%{_userunitdir}/org.dde.session.Daemon1.service
%{_userunitdir}/org.deepin.dde.SoundEffect1.service
%{_userunitdir}/dde-display-task-refresh-brightness.service
%{_userunitdir}/dde-session-initialized.target.wants/dde-display-task-refresh-brightness.service
%{_userunitdir}/dde-session-pre.target.wants/org.dde.session.Daemon1.service

%post
%systemd_post dde-system-daemon.service dde-backlight-helper.service
%tmpfiles_create %{_tmpfilesdir}/dde-daemon.conf
glib-compile-schemas %{_datadir}/glib-2.0/schemas &>/dev/null || :

%preun
%systemd_preun dde-system-daemon.service dde-backlight-helper.service

%postun
%systemd_postun_with_restart dde-system-daemon.service dde-backlight-helper.service
glib-compile-schemas %{_datadir}/glib-2.0/schemas &>/dev/null || :

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3 (version/changelog only upstream).
- Rebase the Bluetooth headset input patch onto 6.3.3; all local
  patches still apply cleanly.

* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2
- Require deepin-power-control >= 2.0.1, matching upstream Debian
  packaging, for the power mode control component.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.
- Rebase the Bluetooth headset input fix onto upstream master 9efba109
  (6.3.2) and refresh 03-bluetooth-headset-input.patch.

* Thu Dec 24 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-2
- Fix Bluetooth headset microphone switching with WirePlumber 0.5:
  derive the card input port for WirePlumber's bluez_input loopback source
  and disable WirePlumber's Bluetooth profile auto-switching via a
  wireplumber.conf.d drop-in, matching Deepin's own configuration.
- Stop returning a bogus error from SetBluetoothAudioMode after a successful
  profile change.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.

* Tue Dec 15 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Install the upstream tmpfiles configuration and create the daemon cache
  directories before dde-system-daemon starts.
- Fix custom wallpaper import and avatar saving: with ProtectSystem=strict,
  the missing /var/cache/wallpapers and /var/cache/deepin/dde-daemon paths
  were read-only, so the daemon could not store either file.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.
- Refresh the polkit policy build patch for the new Makefile.
- Add 02-dde-api-6.3-wayland.patch: 6.3.0 imports the new dde-api
  Wayland packages but still pins a snapshot from before they existed.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Tue Nov 24 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-12
- Use the automatically generated libddcutil soname dependency instead of
  an explicit library Requires.

* Tue Nov 24 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-11
- Require libddcutil for the backlight helper.
- Drop the LightDM-only lock and greeter units; DDM/Treeland handles both
  and Fedora has no lightdm user.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-10
- Move the SELinux policy into the independent dde-daemon-selinux package
  and use an unversioned dependency in both directions.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-9
- Allow init_t to mount over /etc/shadow so the systemd InaccessiblePaths
  sandbox used by dde-backlight-helper and the greeter helpers works in
  enforcing mode.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-8
- Add dde-daemon-selinux, labelling /usr/lib/deepin-daemon as bin_t so
  systemd starts the helpers in unconfined_service_t instead of init_t.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-7
- Add gcc-c++ for cgo C++ sources.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-6
- Require gdk-pixbuf-xlib for the Go gdkpixbuf bindings.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-5
- Use Fedora's pkgconfig(gudev-1.0) name.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Drop the reverse dde-session requirement and make dde-polkit-agent a
  Recommends, removing the session/polkit build cycle.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Use a raw URL for the systemd preset so COPR spec builds work.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Enable dde-system-daemon.service from the dde-daemon package preset.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
