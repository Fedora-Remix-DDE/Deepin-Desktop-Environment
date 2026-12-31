# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global debug_package %{nil}
%global commit 70b471edfda73f48da091d82e26f839adb4e1028
%global shortcommit 70b471ed

Name:           dde-shell
Version:        6.3.3
Release:        3%{?dist}
Summary:        DDE shell, dock and desktop plugin framework
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-shell
Source0:        https://github.com/Fedora-Remix-DDE/dde-shell-enhanced/archive/%{commit}/dde-shell-enhanced-%{commit}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-shell/01-optional-examples.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6QuickTemplates2)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6WaylandCompositor)
BuildRequires:  cmake(Qt6Sql)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6WaylandCompositorPrivate)
BuildRequires:  cmake(Qt6QuickTemplates2Private)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6Tools)
BuildRequires:  dde-api-devel
BuildRequires:  cmake(DDEApplicationManager)
BuildRequires:  cmake(DdeTrayLoader)
BuildRequires:  cmake(TreelandProtocols) >= 0.9.0
BuildRequires:  pkgconfig(wlr-protocols)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-io)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-aux)
BuildRequires:  pkgconfig(xcb-res)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xtst)
BuildRequires:  yaml-cpp-devel

Requires:       dde-application-manager
Requires:       dde-tray-loader
Requires:       treeland-protocols

%description
dde-shell provides the DDE shell process, the dock, the desktop containment
and the plugin framework used by DDE applets.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the dde-shell headers and CMake configuration.

%prep
%autosetup -n dde-shell-enhanced-%{commit} -p1
sed -i '/add_compile_options.*-Werror/d' CMakeLists.txt

%build
%cmake -GNinja -DBUILD_WITH_X11=ON -DBUILD_TESTING=OFF -DBUILD_EXAMPLES=OFF \
  -DINCLUDE_INSTALL_DIR=%{_includedir}/dde-shell \
  -DCMAKE_CXX_FLAGS:STRING="%{build_cxxflags} -Wno-deprecated-declarations"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-shell
%{_libdir}/libdde-shell.so.1*
%{_libdir}/libdde-shell-dock.so.1*
%{_libdir}/libds-notification-shared.so.1*
%{_libdir}/qt6/qml/org/deepin/ds/
%{_libdir}/dde-shell/
%{_datadir}/dde-shell/
%{_datadir}/applications/org.deepin.dde-shell.desktop
%{_datadir}/dsg/configs/org.deepin.dde.shell/
%{_datadir}/dsg/configs/org.deepin.ds.dock/
%{_datadir}/dde-dock/icons/dcc-setting/dcc-multitasking-view.dci
%{_datadir}/dsg/configs/overrides/org.deepin.dde.shell/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/org.deepin.dde.shell.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/org.deepin.dde.shell.json
%{_userunitdir}/dde-shell@.service
%{_userunitdir}/dde-shell-plugin@.service
%exclude %{_libdir}/dde-shell/org.deepin.ds.example*
%exclude %{_datadir}/dde-shell/org.deepin.ds.example*
%exclude %{_datadir}/dsg/configs/org.deepin.dde.shell/org.deepin.ds.example.json

%files devel
%{_includedir}/dde-shell/
%{_libdir}/libdde-shell.so
%{_libdir}/libdde-shell-dock.so
%{_libdir}/libds-notification-shared.so
%{_libdir}/cmake/DDEShell/
%{_libdir}/cmake/DDEShellDock/

%changelog
* Thu Dec 31 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-3
- Reorganize fix/crash into focused commits and pin 70b471ed.
- Reuse shared popup/menu/tooltip Wayland platform windows while hidden
  instead of destroying and recreating wl_surface/EGL/DTK objects; decouple
  the Treeland tooltip from the dock child-popup role and avoid DTK
  decoration on the tooltip window.
- Keep popups on a stable screen, stop screenChanged feedback loops, keep
  submenu WaylandOutput hosts resident, and delay Wayland popup activation
  until the surface is mapped.
- Preserve tray/layer-shell/plugin surface/XEmbed/xdg-activation lifetime
  fixes, taskbar menu anchor and generic task icon scaling fixes.

* Thu Dec 31 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-2
- Recreate layer-shell windows through the public QWindow destroy/create
  lifecycle instead of resetting QWaylandWindow directly on a visible
  window, preventing stale wl_surface use after output changes.
- Pin fix/crash commit 3f6fa5dd.

* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.3.3-1
- Update to 6.3.3 and rebase the fix/crash fork branch onto upstream
  6.3.3 (c08935e5); pin c99ca96a.
- Keep 01-optional-examples.patch (verified against the rebased branch).

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-3
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-2
- Fix the generic taskbar icon rendering at DPR times the normal size under
  fractional scaling by using application-x-desktop as the fallback instead
  of the missing application-default-icon name.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.3.2-1
- Update to 6.3.2.
- Rebase fix/crash onto upstream master 875ba515 and pin commit 12ba465a.
- Refresh 01-optional-examples.patch.

* Wed Dec 23 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-2
- Rebase fix/crash onto upstream master 3e261f4d and update the source
  repository to Fedora-Remix-DDE/dde-shell-enhanced.
- Absorb 02-strip-usr-include.patch and 03-tray-popup-lifecycle.patch into
  the branch; only 01-optional-examples.patch remains in the package.
- Fix layer-shell surface recreation/configure lifetimes, plugin surface
  and XEmbed callback lifetime bugs, foreign toplevel handle guards, tray
  surface removal/popup teardown, and popup/menu/window lifetime handling.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.3.1-1
- Rebase the fix/crash branch onto upstream 6.3.1.
- Keep the tray popup teardown and taskbar app-menu panel-window fixes.
- Verify all three Fedora patches still apply to 6.3.1.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-5
- Rebase the fix/crash branch onto upstream master da8114f6, bringing in
  the dock card resize and Wayland display-mode OSD fixes on top of 6.3.0.
- Keep the tray popup teardown and taskbar app-menu panel-window fixes.
- Add pkgconfig(wlr-protocols) for the new display-mode OSD output
  management protocol sources.
- Refresh all three Fedora patches against the rebased source.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-4
- Keep the tray popup teardown fix: notify delegates before removing tray
  rows, defer removal, close the tray popup through a real close() helper,
  reparent menu/tooltip content before QML destruction, and avoid
  grabToImage during teardown.  Re-check the current surface list before
  the deferred row removal.
- Fix taskbar app context menus by passing the icon anchor to
  LP.Menu.open().  The menu is created inside a ListView delegate, so
  findWindow() could not reach the dock window and the native QMenu had no
  transient parent.  Drop the previous PanelMenu-based DockMenu
  replacement and its incorrect "all LP.Menu paths are broken" rationale.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-3
- Make tray popup teardown safe: notify delegates before removing tray
  rows, close the icon popup when its surface disappears, reparent menu
  and tooltip content back to the owner before QML destruction, and avoid
  grabToImage during teardown.
- Open dock application context menus through the panel's own
  PanelMenu/QQuickWindow popup instead of the native Qt.labs.platform
  QMenu, which cannot attach an xdg_popup to a layer-shell dock.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.3.0-1
- Update to 6.3.0.
- Drop 04-fix-hidden-dock-black-band.patch: upstream now sets
  WA_TranslucentBackground before winId().
- Keep and refresh the Fedora build and tray popup patches.

* Sun Dec 06 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-5
- Sync the wake-up strip patch comment cleanup; no functional change.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-4
- Keep the wake-up strip fix minimal: only set WA_TranslucentBackground
  before winId().  Qt sets WA_NoSystemBackground implicitly, and
  autoFillBackground is already false by default.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-3
- Fix the black strip left after the dock smart-hides: make the 15px
  TreeLandDockWakeUpArea truly translucent by setting
  WA_TranslucentBackground and WA_NoSystemBackground before winId().
  The previous attempt changed dock decoration/content, but treeland-debug
  showed the strip is a separate opaque wake-up layer surface.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-2
- Do not paint the hidden dock surface: disable window shadow, border and
  blur in Hide state and hide the QML content when the window is hidden.
  This attempted to remove the dark strip left at the screen edge on
  Qt 6.11 after the dock smart-hides.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.2-1
- Update to 6.2.2.
* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-6
- Close tray popup hosts on PluginPopup.aboutToDestroy, because
  ShellSurfaceItemProxy.onSurfaceDestroyed is not emitted for plugin
  popup teardown.  This fixes empty menu, panel, tooltip and quick-panel
  frames left behind after an application exits.

* Fri Nov 27 2026 Fedora DDE Remix <fedora-dde-remix@users.noreply.github.com> - 6.2.1-5
- Preserve Fedora C++ build flags while suppressing deprecated declarations.
- Remove the global PIE override; retain CMake shared-library PIC handling.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Add wayland-protocols for ECM's FindWaylandProtocols.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Add cmake(Qt6CorePrivate), required by Qt6 private components.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Require dde-api-devel directly instead of cmake(DDEAPI).

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial Fedora package.
