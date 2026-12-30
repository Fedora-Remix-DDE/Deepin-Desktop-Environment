# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-compressor
Version:        6.6.0
Release:        1%{?dist}
Summary:        Archive manager for the Deepin desktop environment
License:        GPL-3.0-or-later AND GPL-2.0-or-later AND LGPL-2.1-or-later AND MPL-1.1
URL:            https://github.com/linuxdeepin/deepin-compressor
Source0:        %{url}/archive/%{version}/deepin-compressor-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-compressor/01-fix-small-deflate-close.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(KF6Archive)
BuildRequires:  cmake(KF6Codecs)
BuildRequires:  libarchive-devel
BuildRequires:  libzip-devel
BuildRequires:  minizip-ng-compat-devel
BuildRequires:  openssl-devel
BuildRequires:  zlib-devel
BuildRequires:  bzip2-devel
BuildRequires:  xz-devel
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(mount)

Requires:       libarchive
Requires:       p7zip
Requires:       unzip
Requires:       zip
Recommends:     deepin-manual

%description
Deepin Compressor is the archive manager of the Deepin desktop environment.
It supports common archive formats through libarchive and command-line
compressors.

%prep
%autosetup -n deepin-compressor-%{version} -p1
sed -i 's|/lib/qt${QT_VERSION_MAJOR}/bin/lrelease|%{_qt6_bindir}/lrelease|' cmake/translation-generate.cmake

%build
%cmake -GNinja \
  -DQT_VERSION_MAJOR=6 \
  -DDTK_VERSION_MAJOR=6 \
  -DCOMPRESSOR_PLUGIN_PATH=%{_libdir}/deepin-compressor/plugins
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/deepin-compressor
%{_prefix}/lib/deepin-compressor/pzip
%{_datadir}/applications/deepin-compressor.desktop
%{_datadir}/applications/context-menus/
%{_datadir}/dbus-1/interfaces/com.deepin.Compressor.xml
%{_datadir}/dbus-1/services/com.deepin.Compressor.service
%{_datadir}/deepin-compressor/
%{_datadir}/deepin-manual/manual-assets/application/deepin-compressor/
%{_datadir}/dsg/configs/org.deepin.compressor/
%{_datadir}/icons/hicolor/scalable/apps/deepin-compressor.svg
%{_datadir}/mime/packages/deepin-compressor.xml

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.6.0-1
- Update to 6.6.0 archive backend rewrite (libzip/libarchive/minizip/
  sevenzip/rar/single-file backends compiled in, legacy plugin sources
  removed). Drop the old libzip extraction and plugin-library-path
  patches; they target the removed plugin architecture.
- Keep a refreshed small-deflate fix in FlateWriter::close() so ZIPs
  containing tiny files still decode correctly.
- Drop the removed plugins directory from %%files and add bzip2/xz
  build dependencies required by the new link line.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-2
- Build with Clang, -O3, ThinLTO and ld.lld.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-1
- Update to 6.5.43.
- Upstream fixes password-retry and preliminary-list state resets, removes
  the FileArmor permission pre-check, and corrects overwrite-dialog
  filename elision.
- Refresh the three Fedora patches against 6.5.43.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.5.41-3
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.5.41-2
- Add Qt's LibrariesPath to the archive plugin search paths.  The
  hard-coded /usr/lib missed /usr/lib64/deepin-compressor/plugins on
  Fedora, so no archive plugin was found and ZIPs reported a plugin error.
- Always use libzip for ZIP reading and extraction.  The clipzip plugin is
  write-only and upstream no longer installs its unsafe punzip extractor.
- Store very small deflate blocks verbatim.  The custom pzip encoder
  produced zero-filled data for files smaller than 20 bytes, so ZIPs
  created by deepin-compressor failed CRC checks when extracted.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.5.41-1
- Update to 6.5.41.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.38-3
- Add minizip-ng-compat-devel for the minizip plugin.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.38-2
- Add libzip-devel for the zip plugin.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.5.38-1
- Initial Fedora package.
