# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit 1d7e1979c687b7071d75f63f090f9ec41d5a5303
%global shortcommit 1d7e1979

Name:           dde-file-manager
Version:        6.7.0
Release:        10%{?dist}
Summary:        File manager for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-file-manager
Source0:        https://github.com/Fedora-Remix-DDE/dde-file-manager/archive/%{commit}/dde-file-manager-%{commit}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-file-manager/01-fedora-disable-appimage-qt611.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-file-manager/02-pc-remove-libappimage.patch
# Keep the event converter callback in one shared framework definition.
Patch2:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/02e1bdb0b632479ff9d20479982c5abbba7abf84/dde-file-manager/0001-dpf-centralize-event-converter.patch
Patch3:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-file-manager/03-install-scripts-as-programs.patch
Patch4:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-file-manager/04-wayland-non-grabbing-completer-popup.patch
Patch5:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-file-manager/05-valid-devicepolicy-dropin.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  boost-devel
BuildRequires:  pkgconfig(libcryptsetup)
BuildRequires:  deepin-service-manager-devel
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Sql)
BuildRequires:  cmake(Qt6Multimedia)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6WidgetsPrivate)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(DDEShell)
BuildRequires:  cmake(deepin-pdfium)
BuildRequires:  cmake(udisks2-qt6)
BuildRequires:  cmake(dfm6-io)
BuildRequires:  cmake(dfm6-mount)
BuildRequires:  cmake(dfm6-burn)
BuildRequires:  cmake(dfm6-search)
BuildRequires:  util-dfm-devel >= 1.4.7
BuildRequires:  cmake(KF6SyntaxHighlighting)
BuildRequires:  pkgconfig(dde-dock)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-io)
BuildRequires:  pkgconfig(libheif)
BuildRequires:  pkgconfig(mount)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(md4c)
BuildRequires:  pkgconfig(minizip)
BuildRequires:  pkgconfig(polkit-qt6-1)
BuildRequires:  pkgconfig(taglib)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  poppler-cpp-devel
BuildRequires:  polkit-devel
BuildRequires:  openssl-devel

Requires:       dde-shell
Requires:       dde-tray-loader
Requires:       deepin-pdfium
Requires:       udisks2-qt6
Requires:       util-dfm-io
Requires:       util-dfm-mount
Requires:       util-dfm-burn
Requires:       util-dfm-search >= 1.4.7
Requires:       gvfs
Requires:       gvfs-fuse
# GVfs backends for the protocol device monitor (MTP/PTP/AFC) and the
# network mounter (SMB/NFS).  Fedora splits these out of the base gvfs
# package; without them the corresponding devices never appear.
Requires:       gvfs-mtp
Requires:       gvfs-gphoto2
Requires:       gvfs-afc
Requires:       gvfs-smb
Requires:       gvfs-nfs
Requires:       polkit
Requires:       cryfs
Requires:       fuse

%description
dde-file-manager is the Deepin file manager and desktop.  It provides the
file manager application, desktop icons, disk mount integration, file
previews and the Treeland desktop plugin.

%package        libs
Summary:        Shared libraries for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    libs
This package contains the dde-file-manager shared libraries.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description    devel
This package contains the DFM6 base/framework and dfm-extension development
files.

%package        services-plugins
Summary:        deepin-service-manager plugins for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       deepin-service-manager

%description    services-plugins
This package contains the disk encryption, mount, share and USB repair
plugins loaded by deepin-service-manager.

%package        desktop
Summary:        Desktop icons for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       dde-shell
Requires:       dde-tray-loader

%description    desktop
This package contains the Treeland desktop plugin and the Computer, Trash and
Home desktop entries.

%prep
%autosetup -n dde-file-manager-%{commit} -p1
sed -i 's/^    QMutex mutex;/    mutable QMutex mutex;/' include/dfm-base/utils/threadcontainer.h
sed -i -E 's/(^|[^:[:alnum:]_])(kCopyFilePath|kCopy)([^[:alnum:]_]|$)/\1AvfsMenuActionId::\2\3/g' src/plugins/filemanager/dfmplugin-avfsbrowser/menu/avfsmenuscene.cpp

%build
%cmake -GNinja \
  -DOPT_ENABLE_BUILD_UT=OFF \
  -DOPT_ENABLE_BUILD_TESTS=OFF \
  -DBUILD_TESTING=OFF \
  -DCMAKE_CXX_FLAGS:STRING="%{build_cxxflags} -Wno-c++11-narrowing"
%cmake_build

%install
%cmake_install
if [ -d %{buildroot}%{_prefix}/etc ]; then
  cp -a %{buildroot}%{_prefix}/etc/. %{buildroot}%{_sysconfdir}/
  rm -rf %{buildroot}%{_prefix}/etc
fi

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-file-manager
%{_bindir}/dde-file-manager-daemon
%{_bindir}/dde-file-manager-pkexec
%attr(0755,root,root) %{_bindir}/dde-property-dialog
%{_bindir}/dde-file-dialog
%{_bindir}/dde-select-dialog-x11
%{_bindir}/dde-select-dialog-wayland
%{_bindir}/deepin-diskencrypt-service
%{_bindir}/dde-usb-repair-dialog
%{_bindir}/file-manager.sh
%{_libexecdir}/dde-file-manager
%{_libexecdir}/dde-file-manager-preview
%{_libdir}/dde-file-manager/plugins/filemanager-core/
%{_libdir}/dde-file-manager/plugins/previews/
%{_libdir}/dde-file-manager/plugins/common-core/
%{_prefix}/lib/dde-dock/plugins/system-trays/libdde-disk-mount-plugin.so
%{_libdir}/dde-file-manager/tools/
%{_datadir}/applications/dde-file-manager.desktop
%{_datadir}/applications/dde-open.desktop
%{_datadir}/applications/dfm-reencrypt.desktop
%{_datadir}/dde-file-manager/
%{_datadir}/applications/context-menus/.readme
%{_datadir}/dsg/configs/org.deepin.dde.dock/
%{_datadir}/deepin/dde-file-manager/
%{_datadir}/deepin-manual/manual-assets/application/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/
%{_datadir}/dbus-1/interfaces/
%{_datadir}/dbus-1/services/
%{_datadir}/dbus-1/system.d/
%{_datadir}/dbus-1/system-services/
%{_datadir}/polkit-1/actions/
%{_datadir}/polkit-1/rules.d/
%{_datadir}/dsg/configs/org.deepin.dde.file-manager/
%{_datadir}/dsg/configs/overrides/org.deepin.dde.treeland/org.deepin.dde.treeland.app/
%{_datadir}/mime/packages/dtk-dci.xml
%config(noreplace) %{_sysconfdir}/udev/rules.d/
%{_userunitdir}/dde-file-manager.service
%{_userunitdir}/dde-session-initialized.target.wants/dde-file-manager.service

%files libs
%{_libdir}/libdde-file-manager.so.1*
%{_libdir}/libdfm6-base.so.1*
%{_libdir}/libdfm6-framework.so.1*
%{_libdir}/libdfm-extension.so.1*

%files devel
%{_includedir}/dfm-base/
%{_includedir}/dfm-framework/
%{_includedir}/dfm-extension/
%{_libdir}/libdde-file-manager.so
%{_libdir}/libdfm6-base.so
%{_libdir}/libdfm6-framework.so
%{_libdir}/libdfm-extension.so
%{_libdir}/pkgconfig/dfm6-base.pc
%{_libdir}/pkgconfig/dfm6-framework.pc
%{_libdir}/pkgconfig/dfm-extension.pc
%{_libdir}/cmake/dfm6-base/
%{_libdir}/cmake/dfm6-framework/
%{_libdir}/cmake/dfm-extension/

%files services-plugins
%{_libdir}/deepin-service-manager/libdde-filemanager-*.so
%{_datadir}/deepin-service-manager/system/dde-filemanager-*.json
%{_datadir}/deepin-service-manager/other/deepin-diskencrypt-service.json
%{_unitdir}/deepin-service-plugin@org.deepin.Filemanager.*.service.d/
%{_unitdir}/deepin-filemanager-diskencrypt.service
%{_tmpfilesdir}/deepin-diskencrypt-tmpfiles.conf
%config(noreplace) %{_sysconfdir}/systemd/system/deepin-service-group@.service.d/dde-file-manage-service-override.conf

%files desktop
%{_libdir}/dde-file-manager/plugins/desktop-core/
%{_libdir}/dde-shell/org.deepin.ds.desktop.so
%{_datadir}/dde-shell/org.deepin.ds.desktop/
%{_datadir}/applications/dde-computer.desktop
%{_datadir}/applications/dde-trash.desktop
%{_datadir}/applications/dde-home.desktop
%attr(0755,root,root) %{_bindir}/dfm-trash.sh
%{_datadir}/dsg/configs/overrides/org.deepin.dde.treeland/org.deepin.dde.treeland.app/dde-computer/
%{_datadir}/dsg/configs/overrides/org.deepin.dde.treeland/org.deepin.dde.treeland.app/dde-home/
%{_datadir}/dsg/configs/overrides/org.deepin.dde.treeland/org.deepin.dde.treeland.app/dde-trash/

%changelog
* Sat Jan 02 2027 mozixun <mozixun@fedoraproject.org> - 6.7.0-10
- Pin Source0 to Fedora-Remix-DDE/dde-file-manager perf-enhanced branch
  commit 1d7e1979 (based on fork master 3b4d9ab) while keeping Version 6.7.0.
- Cache device information as a snapshot and update it from D-Bus signals:
  add GetBlockDevicesInfo/GetProtocolDevicesInfo to the daemon interface,
  make DeviceProxyManager filter and read the cached snapshot locally with
  legacy-daemon fallback, stop forcing reload=true in
  BlockEntryFileEntity, coalesce ComputerItemWatcher queries, and precompute
  sidebar sort keys so sorting no longer performs synchronous per-comparison
  D-Bus queries.

* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-9
- Remove the invalid empty DevicePolicy setting from the file-manager
  systemd drop-in instead of forcing DevicePolicy=auto. systemd rejects
  and ignores an empty enum value; omitting the setting removes the
  parse error while preserving any stricter DevicePolicy configured by
  other drop-ins or system-wide hardening.

* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-8
- Build with Clang, -O3, ThinLTO and ld.lld.
- Fix the systemd drop-in DevicePolicy reset: use DevicePolicy=auto
  instead of an empty value, which systemd rejects with Invalid argument
  during daemon-reload/upgrades.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-7
- Build with Clang, -O3, ThinLTO and ld.lld.
- Qualify AvfsMenuActionId names that collide with dfmbase enumerators under Clang name lookup.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-6
- Build with Clang, -O3, ThinLTO and ld.lld.
- Allow legacy list-initialization narrowing (qsizetype to int) in the
  upstream organizer plugin so Clang matches GCC's warning-only behavior.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-5
- Build with Clang, -O3, ThinLTO and ld.lld.
- Mark DThreadList::mutex mutable so QMutexLocker in const methods uses a
  non-const QMutex as Clang requires.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-4
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-3
- Drop the obsolete dlnfs automount config entries from %files; upstream 6.7.0
  removed the dlnfs automount scripts and Xsession config.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-2
- Require util-dfm-devel/util-dfm-search >= 1.4.7; dde-file-manager 6.7.0's
  smart-directory plugin uses APIs added in the util-dfm 1.4.7 release.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.7.0-1
- Update to 6.7.0.
- Drop 05-map-renamed-efi-icons.patch and 06-accept-run-media-unmount-owner.patch;
  both changes are merged upstream in 6.7.0.

* Mon Dec 21 2026 mozixun <mozixun@fedoraproject.org> - 6.6.15-2
- Map shared-mime-info's renamed EFI image MIME icons back to the legacy
  icon names shipped by deepin-icon-theme.  Raw disk images (.img) no longer
  fall back to the generic white file icon, and CD images use the theme's
  dedicated icon instead of the generic optical device fallback.
- Accept /run/media/<user>/... in the mount-control owner unmount bypass.
  Fedora's udisks2 mounts removable media under /run/media while the bypass
  only recognized /media/<user>/..., so ejecting a USB drive requested
  org.deepin.Filemanager.MountController authorization.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.6.15-1
- Update to 6.6.15.
- Upstream adds Treeland dialog centring, AT-SPI accessible names, safer
  shred reporting, crash-hook/plugin-blacklist recovery, use-after-free
  fixes in the sidebar and crumb bar, Ctrl+drag copy on cross-process
  Wayland DnD, and Delete-key auto-repeat protection.
- Refresh all five Fedora patches against 6.6.15.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-5
- Use a non-grabbing completion popup on Wayland.  QCompleter::setPopup()
  forces Qt::Popup, and Qt Wayland only creates a grabbing popup when both
  a transient parent and lastInputDevice are available.  When the address
  bar receives its first input through the input method, lastInputDevice
  can still be null, so the popup is rejected and focus churn loses key
  release events; the address bar then keeps inserting '/' characters.
  Replace the popup type with Qt::ToolTip after setPopup() on Wayland so
  it remains an xdg_popup anchored to the address bar without grabbing the
  keyboard, and stop calling activateWindow()/setFocus() for that popup.
  Keep the previous Popup behaviour on non-Wayland platforms.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-4
- Rebuild against Qt 6.12.

* Fri Dec 11 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-3
- Require the GVfs backends used by the protocol device monitor and
  network mounter: gvfs-mtp for Android MTP, gvfs-gphoto2 for PTP,
  gvfs-afc for iOS devices, gvfs-smb for SMB root browsing/GVfs
  fallback, and gvfs-nfs for NFS.  Fedora splits these out of the base
  gvfs package, so phones and network shares did not appear before.

* Mon Dec 07 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-2
- Install dfm-trash.sh and dde-property-dialog as executable programs.
  The 0644 trash helper made the desktop Trash icon fail with systemd
  203/EXEC before it could open trash:///.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-1
- Update to 6.6.13.
- Refresh the libappimage disable patch; upstream now casts the
  QString::arg value to int itself.
- Require md4c for the new markdown preview plugin.
* Fri Nov 27 2026 Fedora DDE Remix contributors - 6.6.7-10
- Centralize the DPF event converter callback in the shared framework.
- Rebuild the desktop and file-manager plugins together with the framework.

* Tue Nov 24 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-9
- Require cryfs and fuse so the vault plugin is usable out of the box.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-8
- Add xcb and xcb-ewmh for the desktop plugins.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-7
- Add deepin-service-manager-devel for the disk encryption service.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-6
- Add libcryptsetup for the vault plugin.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-5
- Add boost-devel for the file manager libraries.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-4
- Add Qt6Svg for the canvas desktop plugin.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-3
- Add cmake(Qt6CorePrivate), required by Qt6 private components.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-2
- Use Fedora's pkgconfig(mount) name.
- Drop libappimage from dfm6-base.pc now that the AppImage code is disabled.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.6.7-1
- Initial Fedora package.
