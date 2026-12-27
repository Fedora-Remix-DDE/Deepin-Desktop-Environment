# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-ocr
Version:        6.6.2
Release:        2%{?dist}
Summary:        OCR service and viewer for the Deepin desktop environment

License:        GPL-3.0-or-later AND LGPL-3.0-or-later AND CC-BY-4.0 AND CC0-1.0 AND MIT
URL:            https://github.com/linuxdeepin/deepin-ocr
Source0:        %{url}/archive/%{version}/deepin-ocr-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/deepin-ocr/01-drop-unused-inferenceengine.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  pkgconfig(dtk6ocr)

Requires:       dtk6ocr
Requires:       hicolor-icon-theme

%description
Deepin OCR provides the com.deepin.Ocr D-Bus service and viewer used by
deepin-screen-recorder, deepin-image-viewer and other Deepin applications.
It performs local text recognition through DTK OCR plugins and models.

%prep
%autosetup -n deepin-ocr-%{version} -p1

sed -i 's/-Wl,--as-need/-Wl,--as-needed/g' src/CMakeLists.txt
%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags} -fopenmp=libgomp -idirafter $(gcc -print-file-name=include)" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags} -fopenmp=libgomp -idirafter $(gcc -print-file-name=include)" \
  -DOpenMP_C_FLAGS:STRING=-fopenmp=libgomp \
  -DOpenMP_CXX_FLAGS:STRING=-fopenmp=libgomp \
  -DOpenMP_C_LIB_NAMES:STRING=gomp \
  -DOpenMP_CXX_LIB_NAMES:STRING=gomp \
  -DOpenMP_gomp_LIBRARY:FILEPATH=%{_libdir}/libgomp.so.1
%cmake_build

%install
%cmake_install

%files
%license LICENSE LICENSES/GPL-3.0-or-later.txt LICENSES/LGPL-3.0-or-later.txt LICENSES/CC-BY-4.0.txt LICENSES/CC0-1.0.txt LICENSES/MIT.txt
%doc README.md
%{_bindir}/deepin-ocr
%{_datadir}/applications/deepin-ocr.desktop
%{_datadir}/dbus-1/services/com.deepin.Ocr.service
%{_datadir}/deepin-ocr/
%{_datadir}/dsg/configs/deepin-ocr/
%{_datadir}/dsg/configs/org.deepin.ocr/
%{_datadir}/icons/hicolor/scalable/apps/deepin-ocr.svg

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.6.2-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Use the libgomp runtime for OpenMP and normalize the upstream --as-needed linker flag for ld.lld.
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.2-1
- Initial Fedora package based on the 6.6.2 upstream tag.
