# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global tag 0.9.3-3

Name:           dde-seatd
Version:        0.9.3
Release:        11%{?dist}
Summary:        Seat management daemon and library for DDE
License:        MIT
URL:            https://github.com/linuxdeepin/dde-seatd
Source0:        %{url}/archive/%{tag}/dde-seatd-%{tag}.tar.gz
Source1:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-seatd/dde-seatd.conf
Source2:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-seatd/90-dde-seatd.preset
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-seatd/01-hold-group-vt-fd.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-seatd/02-wait-for-client-exit-before-vt-restore.patch

BuildRequires:  meson
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  scdoc

Provides:       group(seat) = ZyBzZWF0IC0A

%description
dde-seatd is the DDE fork of seatd.  It provides the seatd daemon and the
libseat seat management library used by Deepin session components.  The
binary and library names intentionally match upstream seatd; this package
conflicts with the Fedora seatd package.

%package        libs
Summary:        Seat management library for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    libs
This package contains the libseat shared library.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n dde-seatd-%{tag} -p1

%build
%meson -Dlibseat-seatd=enabled -Dlibseat-logind=systemd -Dman-pages=disabled -Dwerror=false
%meson_build

%install
%meson_install
install -Dm644 %{SOURCE1} %{buildroot}%{_sysusersdir}/dde-seatd.conf
install -Dm644 %{SOURCE2} %{buildroot}%{_presetdir}/90-dde-seatd.preset

%post
%systemd_post dde-seatd.service

%preun
%systemd_preun dde-seatd.service

%postun
# Do not restart dde-seatd on upgrade: it owns Treeland's libseat session.
%systemd_postun dde-seatd.service

%files
%license LICENSE
%doc README.md
%{_sbindir}/dde-seatd
%{_bindir}/dde-seatd-launch
%{_unitdir}/dde-seatd.service
%{_sysusersdir}/dde-seatd.conf
%{_presetdir}/90-dde-seatd.preset

%files libs
%{_libdir}/libdde-seat.so.1*

%files devel
%{_includedir}/dde-seatd/libseat.h
%{_libdir}/libdde-seat.so
%{_libdir}/pkgconfig/libdde-seat.pc

%changelog
* Fri Jan 01 2027 mozixun <mozixun@fedoraproject.org> - 0.9.3-11
- Replace the blocking five-second VT-restore wait with an asynchronous
  pidfd-driven client teardown. A disconnected libseat client remains on the
  seat until its process exits; dde-seatd then closes its DRM/input fds,
  restores every owned and grouped VT in logind's KD_TEXT -> keyboard ->
  VT_AUTO order, and frees the client without blocking the event loop.
- Never skip VT restore on timeout. During dde-seatd shutdown, keep the event
  loop alive while VT-bound seat clients remain so pending exits still finish
  cleanup before the daemon exits.
- This gives dde-seatd the same controller-release ordering as logind's
  session_drop_controller(), covering graceful SIGTERM, crashes and SIGKILL.

* Thu Dec 31 2026 mozixun <mozixun@fedoraproject.org> - 0.9.3-10
- Wait for a disconnected libseat client process to exit before restoring
  its VT to KD_TEXT. This serializes the fbcon/fbdev forced modeset after
  the compositor has released DRM master/closed its DRM fds, avoiding a
  shutdown hang while preserving the text-console handoff for systemd
  shutdown messages.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 0.9.3-9
- Build with Clang, -O3, ThinLTO and ld.lld.
- Disable warnings-as-errors (-Dwerror=false) and fetch Patch0 from its
  raw URL so COPR can build directly from the spec URL.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 0.9.3-8
- Build with Clang, -O3, ThinLTO and ld.lld.
* Sat Dec 05 2026 mozixun <mozixun@fedoraproject.org> - 0.9.3-7
- Do not restart dde-seatd during package upgrades.  Restarting the seat
  daemon disconnects Treeland's libseat session and restarts the running
  compositor.  This matches the Debian package, which uses
  --no-stop-on-upgrade for both dh_installinit and dh_installsystemd.

* Sat Dec 05 2026 mozixun <mozixun@fedoraproject.org> - 0.9.3-6
- Keep each grouped VT's tty fd open for the lifetime of the VT.  logind
  treats a VT with no open tty as free and starts autovt@ttyN (kmsconvt),
  whose TTYReset resets KDSKBMODE to K_UNICODE and re-enables the kernel
  console VT-switch keys.  This made Alt+F4 switch to tty4 instead of
  closing the focused window.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 0.9.3-1
- Initial Fedora package.
