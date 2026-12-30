# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-grand-search
Version:        6.2.0
Release:        1%{?dist}
Summary:        Global search service for the Deepin desktop environment
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-grand-search
Source0:        %{url}/archive/%{version}/dde-grand-search-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/ee63886cb24a0a8c3f4b072657a49abd3fcde9a3/dde-grand-search/01-fedora-libdir.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/ee63886cb24a0a8c3f4b072657a49abd3fcde9a3/dde-grand-search/02-readme-content.patch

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
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(DDEShell)
BuildRequires:  cmake(dfm6-search)
BuildRequires:  cmake(deepin-qdbus-service)
BuildRequires:  boost-devel
BuildRequires:  lucene++-devel
BuildRequires:  pkgconfig(dde-dock)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(taglib)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libffmpegthumbnailer)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(deepin-pdfium)
BuildRequires:  pkgconfig(libjpeg)

Requires:       dde-shell
Requires:       dde-tray-loader
Requires:       dde-daemon
Requires:       deepin-desktop-base
Requires:       deepin-desktop-schemas
Requires:       deepin-service-manager
Requires:       /usr/bin/glib-compile-schemas
Recommends:     dde-control-center

%description
dde-grand-search provides the DDE global search UI, the search daemon,
Treeland/dde-shell and dde-dock integration, and the file, media, PDF
and text preview plugins used by the desktop search experience.

%prep
%autosetup -n dde-grand-search-%{version} -p1

sed -i 's/-Wl,--as-need/-Wl,--as-needed/g' CMakeLists.txt
%build
export PATH=%{_qt6_bindir}:$PATH
%cmake -GNinja \
  -DQT_VERSION_MAJOR=6 \
  -DBUILD_OS_VERSION=25 \
  -DVERSION=%{version} \
  -DBUILD_TESTING=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%posttrans
glib-compile-schemas %{_datadir}/glib-2.0/schemas &>/dev/null || :

%postun
glib-compile-schemas %{_datadir}/glib-2.0/schemas &>/dev/null || :

%files
%license LICENSE.txt
%license LICENSES/
%doc README.md CHANGELOG.md
%{_bindir}/dde-grand-search
%{_bindir}/dde-grand-search-setting
%{_bindir}/dde-grand-search-daemon
%{_libdir}/dde-grand-search/
%{_libdir}/dde-grand-search-daemon/
%{_prefix}/lib/dde-dock/plugins/libddegrandsearch_dockplugin.so
%{_datadir}/dde-dock/icons/dcc-setting/dcc-search.dci
%{_libdir}/dde-shell/org.deepin.ds.dock.searchitem.so
%{_datadir}/dde-shell/org.deepin.ds.dock.searchitem/
%{_datadir}/glib-2.0/schemas/com.deepin.dde.dock.module.grand-search.gschema.xml
%{_datadir}/dbus-1/services/com.deepin.dde.GrandSearch.service
%{_datadir}/dbus-1/services/com.deepin.dde.GrandSearchSetting.service
%{_datadir}/dbus-1/services/org.deepin.dde.GrandSearchDaemon.service
%{_datadir}/dbus-1/interfaces/com.deepin.dde.GrandSearch.xml
%{_datadir}/dbus-1/interfaces/com.deepin.dde.GrandSearchSetting.xml
%{_datadir}/dde-grand-search/translations/
%{_datadir}/applications/dde-grand-search.desktop
%{_datadir}/deepin-manual/manual-assets/application/dde-grand-search/
%{_datadir}/deepin-service-manager/other/grand-search-daemon.json
%{_datadir}/dsg/configs/org.deepin.dde.grand-search/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.2.0-1
- Update to 6.2.0: add App Store application search, migrate search
  configuration to DConfig, and package the new DConfig metadata.
- Both local patches still apply.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.1.5-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Normalize the upstream --as-needed linker flag for ld.lld.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.1.5-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.1.5-1
- Update to 6.1.5.
* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.1.3-1
- Initial Fedora package for DDE 25/Treeland.
