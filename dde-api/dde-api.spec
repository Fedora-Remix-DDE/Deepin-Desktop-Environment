%global debug_package %{nil}

Name:           dde-api
Version:        6.3.3
Release:        1%{?dist}
Summary:        Go language bindings and helper services for dde-daemon
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-api
Source0:        %{url}/archive/%{version}/dde-api-%{version}.tar.gz
Source1:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-api/90-dde-api.preset
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-api/01-fedora-locale-helper.patch

BuildRequires:  golang
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gdk-pixbuf-xlib-2.0)
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(libcanberra)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(poppler-glib)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)

Requires:       deepin-desktop-base
Requires:       rfkill
Requires:       gvfs
Requires:       dde-api-selinux
Requires:       glibc-locale-source

%description
dde-api provides Go language bindings for dde-daemon and a set of helper
services used by the DDE session (dde-open, sound themes, display helpers,
locale helpers and polkit services).

%package        devel
Summary:        Development files for %{name}
Provides:       cmake(DDEAPI) = %{version}
Provides:       cmake(ddeapi) = %{version}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the DDEAPI C++ header and CMake configuration.

%prep
%autosetup -n dde-api-%{version} -p1

%build
for f in misc/polkit-action/*.policy.in; do cp "$f" "${f%.in}"; done
export GO111MODULE=on
export GOFLAGS="-mod=mod"
export GOPATH=%{_builddir}/gopath
%make_build build-binary build-dev INSTALL_LOCALE_HELPER=1

%install
export GO111MODULE=on
export GOFLAGS="-mod=mod"
export GOPATH=%{_builddir}/gopath
make DESTDIR=%{buildroot} install-binary install-misc INSTALL_LOCALE_HELPER=1 SYSTEMD_SERVICE_DIR=%{_unitdir} LIBDIR=%{_prefix}/lib
install -Dm644 misc/sysusers/deepin-daemon.conf %{buildroot}%{_sysusersdir}/deepin-daemon.conf
install -Dm644 %{SOURCE1} %{buildroot}%{_presetdir}/90-dde-api.preset
sed -i 's|set(DDE_API_INCLUDE_DIRS "/usr/include")|set(DDE_API_INCLUDE_DIRS "")|' %{buildroot}%{_datadir}/cmake/DDEAPI/DDEAPIConfig.cmake

# Drop the Debian sudo-group exception from polkit's unused state directory.
# Keep the installed .policy action and administrator authentication unchanged.
rm -f %{buildroot}%{_var}/lib/polkit-1/rules.d/org.deepin.dde.device.rules
# The pinned source installs no other files below this package-specific tree.
rmdir %{buildroot}%{_var}/lib/polkit-1/rules.d \
  %{buildroot}%{_var}/lib/polkit-1

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-open
%{_prefix}/lib/deepin-api/
%{_datadir}/dde-api/
%{_datadir}/dbus-1/services/
%{_datadir}/dbus-1/system-services/
%{_datadir}/dbus-1/system.d/
%{_datadir}/polkit-1/actions/
%{_datadir}/icons/hicolor/
%{_sysusersdir}/deepin-daemon.conf
%{_unitdir}/deepin-api-device.service
%{_unitdir}/deepin-login-sound.service
%{_unitdir}/deepin-shutdown-sound.service
%{_unitdir}/deepin-sound-theme-player.service
%{_unitdir}/deepin-locale-helper.service
%{_presetdir}/90-dde-api.preset

%files devel
%{_includedir}/dde-api/
%{_datadir}/cmake/DDEAPI/

%post
%systemd_post deepin-login-sound.service deepin-shutdown-sound.service deepin-api-device.service deepin-sound-theme-player.service deepin-locale-helper.service
# The systemd post macro only applies presets on first install.  Repair
# systems upgraded from versions where the helper was left disabled.
if [ $1 -ge 2 ] && [ -d /run/systemd/system ] && [ -x /usr/bin/systemctl ]; then
    systemctl preset deepin-locale-helper.service >/dev/null 2>&1 || :
fi

%preun
%systemd_preun deepin-login-sound.service deepin-shutdown-sound.service deepin-api-device.service deepin-sound-theme-player.service deepin-locale-helper.service

%postun
%systemd_postun_with_restart deepin-login-sound.service deepin-shutdown-sound.service deepin-api-device.service deepin-sound-theme-player.service deepin-locale-helper.service

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Update to 6.3.1.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.
- Add the new Go Wayland transport helpers compiled by build-dev; the
  installed file list is unchanged.

* Mon Dec 07 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-2
- Ship a systemd preset for deepin-locale-helper.service and reapply it on
  upgrade.  Fedora's 99-default-disable.preset left the unit disabled, so
  the dbus-org.deepin.dde.LocaleHelper1.service alias was never created and
  LangSelector could not activate the locale helper.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Fri Nov 27 2026 Fedora DDE Remix contributors - 6.2.1-9
- Omit the unused Debian sudo-group polkit rule and its empty directories.
- Preserve the packaged action and its administrator authentication policy.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-8
- Generate locales with localedef --no-archive so a stale or incompatible
  /usr/lib/locale/locale-archive cannot make language switching fail.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-7
- Enable the locale helper service and adapt it to Fedora: write
  /etc/locale.conf and generate locales with localedef instead of the
  Debian locale-gen/locale.gen machinery.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-6
- Move the SELinux policy into the independent dde-api-selinux package and
  use an unversioned dependency in both directions.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-5
- Add dde-api-selinux, labelling /usr/lib/deepin-api as bin_t so systemd
  starts the helpers in unconfined_service_t instead of init_t.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Provide cmake(DDEAPI) explicitly; the fileattr provide is missing in COPR.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Add gcc-c++ and gudev for the remaining cgo targets.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Require gdk-pixbuf-xlib for the Go gdkpixbuf bindings.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
