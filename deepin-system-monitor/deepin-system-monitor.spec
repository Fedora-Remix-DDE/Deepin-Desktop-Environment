# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-system-monitor
Version:        6.5.53
Release:        5%{?dist}
Summary:        System monitor for the Deepin desktop environment

License:        GPL-3.0-or-later AND MIT AND LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/deepin-system-monitor
Source0:        %{url}/archive/%{version}/deepin-system-monitor-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-system-monitor/01-skip-ts-convert.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-system-monitor/02-security-memory-safety.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(PolkitQt6-1)
BuildRequires:  dde-tray-loader-devel
BuildRequires:  pkgconfig(dde-dock)
BuildRequires:  pkgconfig(libnl-3.0)
BuildRequires:  pkgconfig(libnl-route-3.0)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  libpcap-devel
BuildRequires:  libxcb-devel
BuildRequires:  libXext-devel
BuildRequires:  xcb-util-wm-devel
BuildRequires:  libicu-devel
BuildRequires:  systemd-devel

Requires:       dde-tray-loader
Requires:       deepin-service-manager
Requires:       polkit
Requires:       hicolor-icon-theme
Requires:       dde-daemon-selinux
Requires:       deepin-system-monitor-selinux
Recommends:     deepin-manual

%description
Deepin System Monitor displays CPU, memory, disk and network usage,
lists processes and services, and provides the DDE dock plugin that shows
system load in the panel.

%prep
%autosetup -n deepin-system-monitor-%{version} -p1
sed -i -e 's/ErrorContext ec = {};/ErrorContext ec;/g' -e 's/ErrorContext ec1 = {};/ErrorContext ec1;/g' -e 's/^\([[:space:]]*\)ec = {};/\1ec = ErrorContext();/g' deepin-system-monitor-main/process/process_db.cpp deepin-system-monitor-plugin-popup/process/process_db.cpp
sed -i -e 's/^CapabilityBoundingSet=.*/CapabilityBoundingSet=/' -e 's/^AmbientCapabilities=.*/AmbientCapabilities=/' deepin-system-monitor-system-server/misc/deepin-system-monitor-system-server.service

%build
%cmake -GNinja -DVERSION=%{version} -DDOTEST=OFF -DENABLE_DKAPTURE=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%post
%systemd_post deepin-system-monitor-system-server.service

%preun
%systemd_preun deepin-system-monitor-system-server.service

%postun
%systemd_postun_with_restart deepin-system-monitor-system-server.service

%files
%license LICENSE
%doc README.md
%{_bindir}/deepin-system-monitor
%{_bindir}/deepin-system-monitor-plugin-popup
%{_bindir}/deepin-system-monitor-server
%{_prefix}/lib/dde-dock/plugins/libdeepin-system-monitor-plugin.so
%{_prefix}/lib/dde-dock/plugins/libsystem-monitor.so
%{_prefix}/lib/deepin-daemon/deepin-system-monitor-system-server
%{_unitdir}/deepin-system-monitor-system-server.service
%{_libdir}/deepin-service-manager/libdeepin-system-monitor-daemon.so
%{_datadir}/applications/deepin-system-monitor.desktop
%{_datadir}/dbus-1/services/com.deepin.SystemMonitorPluginPopup.service
%{_datadir}/dbus-1/services/com.deepin.SystemMonitorServer.service
%{_datadir}/dbus-1/system-services/org.deepin.SystemMonitorSystemServer.service
%{_datadir}/dbus-1/system.d/org.deepin.SystemMonitorSystemServer.conf
%{_datadir}/dde-dock/icons/dcc-setting/dcc-system-monitor.dci
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/org.deepin.system-monitor.json
%{_datadir}/deepin-service-manager/other/deepin-system-monitor-system-server.json
%{_datadir}/deepin-service-manager/user/deepin-system-monitor-daemon.json
%{_datadir}/deepin-system-monitor/
%{_datadir}/deepin-system-monitor-plugin/
%{_datadir}/deepin-system-monitor-dde-shell-plugin/
%{_datadir}/deepin-system-monitor-plugin-popup/
%{_datadir}/deepin-manual/manual-assets/application/deepin-system-monitor/
%{_datadir}/dsg/configs/org.deepin.system-monitor/
%{_datadir}/glib-2.0/schemas/com.deepin.dde.dock.module.system-monitor.gschema.xml
%{_datadir}/polkit-1/actions/com.deepin.pkexec.deepin-system-monitor.policy
%{_datadir}/polkit-1/actions/org.deepin.deepin-system-monitor-system-server.policy

%changelog
* Tue Dec 29 2026 mozixun <mozixun@fedoraproject.org> - 6.5.53-5
- Backport security and memory-safety fixes from
  Fedora-Remix-DDE/deepin-system-monitor PR #829: use the kernel UAPI
  ethtool_cmd (fixes the stack-smashing crash/restart loop), bound X11
  property/icon parsing, validate Flatpak and /proc stat/environ input,
  and harden the root system-server (DKapture payload bounds, polkit
  check before systemctl, exact unit matching).
- Disable DKapture: libdkapture.so is not available on Fedora. Drop the
  unused CAP_SYS_PTRACE/CAP_KILL/CAP_BPF/CAP_PERFMON/CAP_SYS_ADMIN from
  the system-server unit.
- Keep the Clang -O3 ThinLTO + ld.lld build flags.

* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 6.5.53-4
- Build with Clang, -O3, ThinLTO and ld.lld.
- Apply the ErrorContext explicit-constructor fix to both the main and
  popup-plugin copies of process_db.cpp.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.5.53-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Construct and reset ErrorContext without copy-list-initialization so Clang accepts the explicit constructor.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.5.53-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -O2.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.5.53-1
- Update to 6.5.53.
- Drop 02-system-monitor-tray-carrier.patch.  Upstream now makes the V3
  dde-shell plugin a pure-card plugin (Attribute_HasCard only), so there is
  no tray carrier to hide and the old item key workaround is obsolete.
- Upstream also fixes SIGTERM/D-Bus name release, adds missing AT-SPI
  accessible names, and aligns the dock card metrics with the media card.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.5.51-3
- Rebuild against Qt 6.12.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.5.51-2
- Give the V3 dde-shell system monitor tray carrier a dedicated item key
  and hide it through the dock hidden-surface mechanism, so it no longer
  collides with the legacy V2 system monitor icon.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.5.51-1
- Update to 6.5.51.
- Build the new dde-shell monitor plugin and add its Qt Qml/Quick/Network
  build dependencies.
* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.5.49-3
- Move the SELinux policy into the independent deepin-system-monitor-selinux
  package and use unversioned dependencies in both directions.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.5.49-2
- Add deepin-system-monitor-selinux, allowing init_t to set up the
  InaccessiblePaths mounts for /etc/shadow and /etc/selinux.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.49-1
- Initial Fedora package.
