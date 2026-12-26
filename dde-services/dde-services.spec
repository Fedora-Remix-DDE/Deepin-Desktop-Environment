# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit fa9f2bfd1bb6a31b0cb0c558323711ef427a3bcd
%global shortcommit fa9f2bf

Name:           dde-services
Version:        6.3.2
Release:        0.4.20261225git%{shortcommit}%{?dist}
Summary:        DDE system and session service plugins
License:        GPL-3.0-or-later AND LGPL-3.0-or-later AND MIT
URL:            https://github.com/Fedora-Remix-DDE/dde-services
Source0:        %{url}/archive/%{commit}/dde-services-%{commit}.tar.gz
# Brightness keys on a Treeland that only has treeland_output_manager_v2
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-services/01-shortcut-port-brightness-keys-to-output-manager-v2.patch
# Same port for the power saving brightness drop in the session power plugin
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-services/02-power-port-brightness-control-to-output-manager-v2.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6DConfig)
BuildRequires:  cmake(TreelandProtocols) >= 0.8.0
BuildRequires:  pkgconfig(treeland-protocols)
BuildRequires:  cmake(deepin-qdbus-service)
BuildRequires:  dbus-daemon
BuildRequires:  pkgconfig(libpcap)
BuildRequires:  pkgconfig(polkit-qt6-1)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wlr-protocols)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xscrnsaver)
BuildRequires:  pkgconfig(x11-xcb)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-keysyms)
BuildRequires:  pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(xcb-record)
BuildRequires:  pkgconfig(xcb-xinput)
BuildRequires:  pkgconfig(xcb-xtest)
BuildRequires:  pkgconfig(xtst)
BuildRequires:  libpcap-devel
BuildRequires:  polkit-devel

Requires:       deepin-service-manager
Requires:       deepin-power-control >= 2.0.6
Requires:       dde-daemon

%description
dde-services contains the DDE service-manager plugins and helper tools for
shortcuts, power, XSettings, ambient brightness, wallpaper caching and
desktop integration.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the DdeShortcutI18n CMake module.

%prep
%autosetup -p1 -n dde-services-%{commit}

%build
%cmake -GNinja -DENABLE_COVERAGE=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-shortcut-tool
%{_bindir}/extract_shortcuts_i18n
%{_libdir}/deepin-service-manager/libplugin-*.so
%{_libexecdir}/dde-services/
%{_libexecdir}/dde-global-shortcuts-provider
%{_datadir}/deepin-service-manager/
%{_datadir}/dde-global-shortcuts-provider/
%{_datadir}/deepin/org.deepin.dde.keybinding/
%{_datadir}/dbus-1/services/
%{_datadir}/dbus-1/system-services/
%{_datadir}/dbus-1/system.d/
%{_datadir}/dsg/configs/
%{_datadir}/plugin-power-session/translations/
%{_datadir}/polkit-1/actions/
%{_unitdir}/deepin-service-plugin@org.deepin.dde.WallpaperCache.service.d/override.conf
%{_userunitdir}/org.deepin.dde.XSettings1.service
%{_userunitdir}/dde-global-shortcuts-provider.service
%{_userunitdir}/dde-session-pre.target.wants/org.deepin.dde.XSettings1.service

%files devel
%{_prefix}/lib/cmake/DdeShortcutI18n/

%changelog
* Tue Dec 29 2026 jhenrique09 <22119113+jhenrique09@users.noreply.github.com> - 6.3.2-0.4.20261225gitfa9f2bf
- Port the brightness keys and the power saving brightness drop to
  treeland_output_manager_v2. Treeland no longer advertises the v1 interface
  they used, so the keys did nothing and the power saving mode left the
  brightness alone.

* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-0.3.20261225gitfa9f2bf
- Require deepin-power-control >= 2.0.6, matching upstream Debian
  packaging, so the power plugin can manage modes through TLP or the
  power-profiles-daemon fallback.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-0.2.20261225gitfa9f2bf
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-0.1.20261225gitfa9f2bf
- Rebase the Fedora Remix branch onto upstream master 98ba3a6 (6.3.2)
  and update the snapshot to commit fa9f2bf with the GlobalShortcuts
  duplicate-trigger fix.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-0.1.20261217gitff9326c
- Rebase the Fedora Remix branch onto the released upstream 6.3.1 tag and
  update to the 6.3.1 snapshot with the GlobalShortcuts duplicate-trigger fix.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-0.1.20261216git53b2105
- Move the Fedora Remix branch onto the released upstream 6.3.0 tag; the
  branch now contains only the GlobalShortcuts duplicate-trigger fix.
- Pick up the 6.3.0 GlobalShortcuts portal provider, XDG shortcut parsing,
  portal shortcut store, power/RDP and ambient-brightness updates.
- Add the xcb-randr, xcb-record, treeland-protocols and Qt6Test build
  requirements used by the new shortcut/power backends and their tests.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-0.6.20261209git2983944
- Rebuild against Qt 6.12.

* Wed Dec 09 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-0.5.20261209git2983944
- Pick up the Fedora Remix fork commit that resolves duplicate triggers
  inside one GlobalShortcuts Bind request instead of failing the complete
  request with Keybinding1.Error.Conflict.
- Keep a trigger owned by another live session; prefer the current Bind's
  newly declared ID and persist a stale historical ID as disabled.
- Drop the package-local patch; the fork commit is the delta.

* Wed Dec 09 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-0.4.20261209gitf22b96b
- Resolve duplicate triggers inside one GlobalShortcuts Bind request instead
  of failing the complete request with Keybinding1.Error.Conflict.
- Prefer the current Bind's new shortcut over a stale historical ID when
  migrating Chrome/Electron profile UUIDs, persist the stale ID as disabled,
  and return the successfully bound subset.
- Add regression coverage for stale-history migration, two new IDs sharing a
  trigger, and preserving a trigger owned by another live session.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-0.3.20261120gitf22b96b
- Package the new dde-global-shortcuts-provider binary, user service and
  translation directory installed by the f22b96b snapshot.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-0.2.20261120gitf22b96b
- Add the Qt6GuiPrivate, Qt6WaylandClientPrivate and xkbcommon build
  requirements introduced by the f22b96b shortcut code on Qt 6.11.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-0.1.20261120gitf22b96b
- Temporarily package the post-6.2.1 master snapshot f22b96b so the
  shortcut tool uses treeland_compositor_action_v1 and the GlobalShortcuts
  portal provider chain is available to xdg-desktop-portal-dde.
- This is a temporary source pin; revert to the next released 6.2.2
  tarball when it is available.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Require dbus-daemon for the unit tests.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
