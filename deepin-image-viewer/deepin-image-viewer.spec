# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-image-viewer
Version:        6.1.9
Release:        5%{?dist}
Summary:        Image viewer for the Deepin desktop environment

License:        GPL-3.0-or-later AND CC0-1.0 AND CC-BY-4.0
URL:            https://github.com/linuxdeepin/deepin-image-viewer
Source0:        %{url}/archive/%{version}/deepin-image-viewer-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-image-viewer/01-system-opencv.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6PrintSupport)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6Declarative)
BuildRequires:  pkgconfig(deepin-ocr-plugin-manager)
BuildRequires:  pkgconfig(ncnn)
BuildRequires:  pkgconfig(opencv4)
BuildRequires:  pkgconfig(libraw)
BuildRequires:  pkgconfig(libexif)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libheif)

Requires:       deepin-ocr-plugin-manager
Requires:       deepin-ocr
Requires:       dtk6declarative
Requires:       qt6-qtdeclarative
Requires:       qt6-qt5compat
Requires:       qt6-qtsvg
Requires:       hicolor-icon-theme
Recommends:     qt6-qtimageformats
Recommends:     kf6-kimageformats
Recommends:     deepin-manual

%description
Deepin Image Viewer is an image viewing tool with a fashion interface and
smooth performance.  It supports common image formats, RAW images, basic
editing and OCR-based live text.

%prep
%autosetup -n deepin-image-viewer-%{version} -p1

sed -i 's/-Wl,--as-need/-Wl,--as-needed/g' src/CMakeLists.txt
%build
%cmake -GNinja -DQT_VERSION_MAJOR=6 -DDTK_VERSION_MAJOR=6 \
  -DCMAKE_C_FLAGS:STRING="%{build_cflags} -fopenmp=libgomp" \
  -DCMAKE_CXX_FLAGS:STRING="%{build_cxxflags} -fopenmp=libgomp"
%cmake_build

%install
%cmake_install

%files
%license LICENSE.txt
%doc README.md
%{_bindir}/deepin-image-viewer
%{_libdir}/qt6/plugins/imageformats/libxraw.so*
%{_datadir}/applications/deepin-image-viewer.desktop
%{_datadir}/applications/context-menus/deepin-print-pictures.conf
%{_datadir}/dbus-1/services/com.deepin.imageViewer.service
%{_datadir}/deepin-image-viewer/
%{_datadir}/deepin-manual/manual-assets/application/deepin-image-viewer/
%{_datadir}/dsg/configs/org.deepin.imageviewer/
%{_datadir}/icons/hicolor/scalable/apps/deepin-image-viewer.svg

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.1.9-5
- Build with Clang, -O3, ThinLTO and ld.lld.
- Use the libgomp runtime for the OpenMP flag inherited from libraw.
- Keep the default build type so the upstream Release hardening block does
  not enable -ffile-prefix-map and leave the debugsource package empty.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.1.9-4
- Build with Clang, -O3, ThinLTO and ld.lld.
- Use the libgomp runtime for the OpenMP flag inherited from libraw.
- Keep the final optimization level at -O3.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.1.9-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Normalize the upstream --as-needed linker flag for ld.lld.
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.9-2
- Require deepin-ocr for the com.deepin.Ocr D-Bus service used by the
  toolbar text recognition action.

* Thu Dec 17 2026 mozixun <mozixun@fedoraproject.org> - 6.1.9-1
- Update to 6.1.9.
- Add cmake(Dtk6Gui) for the new DTK SVG renderer.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.1.8-1
- Update to 6.1.8.
- Drop 02-raw-plugin-null-device.patch; upstream now checks for a null
  device in the xraw capabilities() path.
- Upstream also adds AT-SPI accessible names, reuses view delegates to stop
  memory growth when switching images, and adds V27 DFM daemon compatibility.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.1.6-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.1.6-1
- Update to 6.1.6.
- Add the new required libexif, libtiff and libheif build dependencies.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.4-2
- Fix a null-device crash in the RAW image plugin.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.4-1
- Initial Fedora package.
