# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-network-core
Version:        6.3.3
Release:        3%{?dist}
Summary:        DDE network library, service and desktop plugins
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-network-core
Source0:        %{url}/archive/%{version}/dde-network-core-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-network-core/01-skip-dss-plugin.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-network-core/02-has-secret-polkit-fallback.patch
Patch2:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/46405368e3abd64cfdb65f8b4bc6081982788cd8/dde-network-core/03-initialize-network-active.patch
Patch3:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/4170fe3253880c4ba1e38309952844fcb508c88d/dde-network-core/04-stop-default-bus-registration.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(KF6NetworkManagerQt)
BuildRequires:  cmake(DdeControlCenter)
BuildRequires:  cmake(DdeDock)
BuildRequires:  pkgconfig(libnm)
BuildRequires:  pkgconfig(gsettings-qt6)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  libcurl-devel
BuildRequires:  systemd-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  qt6-linguist
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  dde-control-center-devel >= 6.2.1
BuildRequires:  dde-tray-loader-devel >= 6.2.1

Requires:       NetworkManager
Requires:       dde-daemon
Requires:       deepin-service-manager
Requires:       kf6-networkmanager-qt
Requires:       gsettings-qt6
Requires:       polkit
Recommends:     NetworkManager-wifi
Recommends:     NetworkManager-wwan
Recommends:     dnsmasq

%description
dde-network-core provides the DDE network state library, the Network1
service plugin, the control center network module, the dock network tray
plugin and the network secret dialog.

The lock-screen network module is not built because the session shell is
not part of the Fedora DDE port.

%package        devel
Summary:        Development files for dde-network-core
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Development headers and pkg-config metadata for dde-network-core.

%package -n     dcc-network-plugin
Summary:        Network module for the DDE control center
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       dde-control-center >= 6.2.1
Recommends:     NetworkManager-openvpn
Recommends:     NetworkManager-l2tp
Recommends:     NetworkManager-pptp
Recommends:     NetworkManager-vpnc
Recommends:     NetworkManager-openconnect
Recommends:     NetworkManager-strongswan
Recommends:     NetworkManager-sstp

%description -n dcc-network-plugin
The network configuration module for the DDE control center.

%package -n     dock-network-plugin
Summary:        Network plugin for the DDE dock
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       dde-tray-loader

%description -n dock-network-plugin
The network tray plugin for the DDE dock.

%prep
%autosetup -n dde-network-core-%{version} -p1

%build
%cmake -GNinja \
  -DBUILD_TESTS=OFF \
  -DBUILD_EXAMPLE=OFF \
  -DBUILD_DSS_PLUGIN=OFF \
  -DENABLE_DEEPIN_NMQT=OFF \
  -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir} \
  -DCMAKE_INSTALL_LOCALSTATEDIR=%{_localstatedir}
%cmake_build

%install
%cmake_install

%files
%license LICENSES/
%doc README.md
%{_libdir}/libdde-network-core6.so.*
%{_datadir}/dde-network-core/translations/
%{_datadir}/dsg/configs/org.deepin.dde.network/
%{_libdir}/deepin-service-manager/libnetwork-service.so
%{_datadir}/deepin-service-manager/system/plugin-system-network.json
%{_datadir}/deepin-service-manager/user/plugin-session-network.json
%{_datadir}/deepin-service-manager/network-service/translations/
%config(noreplace) %{_sysconfdir}/NetworkManager/conf.d/deepin.dde.daemon.conf
%config(noreplace) %{_sysconfdir}/NetworkManager/conf.d/20-keyfile-crypto-dbus.conf
%{_datadir}/dbus-1/system.d/org.deepin.dde.Network1.conf
%{_datadir}/polkit-1/actions/com.deepin.dde.network.policy
%{_prefix}/lib/deepin-daemon/dde-network-secret-dialog

%files devel
%{_includedir}/libddenetworkcore/
%{_libdir}/libdde-network-core6.so
%{_libdir}/pkgconfig/dde-network-core.pc

%files -n dcc-network-plugin
%{_libdir}/dde-control-center/plugins_v1.1/network/
%{_datadir}/dde-control-center/translations/v1.1/network_*.qm
%{_datadir}/dsg/configs/org.deepin.dde.control-center/network/
%{_datadir}/dde-control-center/permission-interfaces/org.deepin.dcc-network.json
%{_datadir}/dde-control-center/permission-interfaces/org.deepin.system-network.json

%files -n dock-network-plugin
%{_prefix}/lib/dde-dock/plugins/system-trays/libdock-network-plugin.so
%{_datadir}/dock-network-plugin/translations/
%{_datadir}/dde-dock/icons/dcc-setting/dcc-network.dci

%changelog
* Thu Dec 31 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-3
- Add 04-stop-default-bus-registration.patch (upstream PR #702): remove
  the redundant QDBusConnection::systemBus().registerService() calls in
  the system network plugin. They stole the org.deepin.dde.Network1 name
  from deepin-service-manager's named connection, so
  /org/deepin/service/SystemNetwork and /org/deepin/dde/Network1 returned
  UnknownObject and the control center Wi-Fi switch became stuck.

* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-2
- Add 03-initialize-network-active.patch (upstream PR #700): initialize
  NetStatus::m_networkActive and m_hoverType.  The uninitialized bool could
  be turned into an invalid QPalette::ColorRole when the quick panel was
  created, crashing dock-network-plugin inside dde-tray-loader.

* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3: on-demand secret fetching, hasSecret D-Bus API,
  showPasswordRevealButton default enabled, and NetworkManager keyfile
  crypto-dbus configuration.
- Add 02-has-secret-polkit-fallback.patch (upstream PR pending): fall back
  to Polkit for hasSecret when deepin-security-loader is absent, so VPN
  connections still work on Fedora.
- Package the new 20-keyfile-crypto-dbus.conf and
  org.deepin.system-network.json files.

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
- Drop 02-nm-api-compat.patch: upstream merged the ENABLE_DEEPIN_NMQT
  switch and the stock-NetworkManager compatibility helpers.
- Keep 01-skip-dss-plugin.patch for the optional lock-screen plugin.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-8
- Keep ENABLE_DEEPIN_NMQT defaulting to OFF for standard GNU/Linux
  builds and enable it unconditionally in debian/rules for Deepin 25.
  Fedora still passes OFF.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-7
- Use the existing ENABLE_DEEPIN_NMQT switch and keep activation D-Bus
  calls asynchronous.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-6
- Select the NetworkManager ABI at build time with the existing
  ENABLE_DEEPIN_NMQT switch instead of probing it at runtime.  Fedora
  builds use the stock API; Deepin builds keep the private
  ActivateConnection2 path.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-5
- Consolidate all DDE-side NetworkManager compatibility changes into
  02-nm-api-compat.patch.  Fedora's NetworkManager is not patched.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Mask the Deepin-only Reapply PRESERVE_DHCP flag on stock NetworkManager
  and log Reapply failures.
- Fix the session/system network D-Bus service name and the session hook
  object path.
- Do not pre-fill the previous secret when NM requests a new password, and
  make the Wayland password dialog a regular toplevel window.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Detect the Deepin NetworkManager extensions at runtime and fall back to
  the standard ActivateConnection API on stock NetworkManager, so WiFi
  activation works on Fedora without a patched NetworkManager.
- Report activation failures instead of silently ignoring the D-Bus error.

* Tue Nov 24 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Add qt6-qtbase-private-devel; Qt6WaylandClientPrivate needs
  Qt6CorePrivate, which the previous local buildroot provided implicitly.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package for DDE 25/Treeland.
- Build the control center and dock network plugins; skip the lock-screen
  plugin because dde-session-shell is not packaged yet.
