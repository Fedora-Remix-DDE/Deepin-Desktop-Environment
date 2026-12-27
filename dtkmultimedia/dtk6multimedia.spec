# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dtk6multimedia
Version:        6.0.5
Release:        2%{?dist}
Summary:        Deepin Toolkit multimedia, OCR and table recognition modules

License:        LGPL-3.0-or-later AND GPL-2.0-or-later AND Apache-2.0 AND BSL-1.0 AND CC0-1.0 AND CC-BY-4.0 AND MIT
URL:            https://github.com/linuxdeepin/dtkmultimedia
Source0:        %{url}/archive/%{version}/dtkmultimedia-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/01-fedora-opencv-ncnn.patch
Patch1:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/02-fix-shared-linker-flags.patch
Patch2:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/03-ffmpeg9-compat.patch
Patch3:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/04-mpv-soname.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Multimedia)
BuildRequires:  cmake(Qt6MultimediaWidgets)
BuildRequires:  cmake(Qt6OpenGLWidgets)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(ncnn)
BuildRequires:  pkgconfig(opencv4)
BuildRequires:  pkgconfig(libonnxruntime)
BuildRequires:  mpv-devel
BuildRequires:  ffmpegthumbnailer-devel
BuildRequires:  gstreamer1-devel
BuildRequires:  gstreamer1-plugins-base-devel
BuildRequires:  libXtst-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  libusb1-devel
BuildRequires:  libv4l-devel
BuildRequires:  portaudio-devel
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  libdvdnav-devel
BuildRequires:  systemd-devel

%description
Deepin Toolkit multimedia module providing the dtk6multimedia and
dtk6multimediawidgets libraries, the dtk6ocr OCR plugin API with built-in
PaddleOCR v2/v5 models, and the dtk6tablerecognizer table recognition
library with its ONNX model.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%package -n     dtk6ocr
Summary:        DTK OCR library, plugins and models

%description -n dtk6ocr
The DTK OCR module provides the Dtk::Ocr::DOcr plugin API, the built-in
PaddleOCR v2/v5 plugins and their ncnn models used by Deepin OCR and other
Deepin applications.

%package -n     dtk6ocr-devel
Summary:        Development files for dtk6ocr
Requires:       dtk6ocr%{?_isa} = %{version}-%{release}

%description -n dtk6ocr-devel
This package contains development files for dtk6ocr.

%package -n     dtk6tablerecognizer
Summary:        DTK table recognition library and models
Requires:       dtk6ocr%{?_isa} = %{version}-%{release}

%description -n dtk6tablerecognizer
The DTK table recognition module provides table structure detection and
OCR-based table recognition.

%package -n     dtk6tablerecognizer-devel
Summary:        Development files for dtk6tablerecognizer
Requires:       dtk6tablerecognizer%{?_isa} = %{version}-%{release}
Requires:       dtk6ocr-devel%{?_isa} = %{version}-%{release}

%description -n dtk6tablerecognizer-devel
This package contains development files for dtk6tablerecognizer.

%prep
%autosetup -n dtkmultimedia-%{version} -p1

%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DDTK_VERSION=%{version} \
  -DBUILD_DOCS=OFF \
  -DBUILD_EXAMPLES=OFF \
  -DBUILD_TESTING=OFF \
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
%license LICENSE LICENSES/GPL-2.0-or-later.txt LICENSES/LGPL-3.0-or-later.txt LICENSES/Apache-2.0.txt LICENSES/BSL-1.0.txt LICENSES/CC0-1.0.txt LICENSES/CC-BY-4.0.txt LICENSES/MIT.txt
%doc README.md
%{_libdir}/libdtk6multimedia.so.6*
%{_libdir}/libdtk6multimediawidgets.so.6*

%files devel
%{_libdir}/libdtk6multimedia.so
%{_libdir}/libdtk6multimediawidgets.so
%{_includedir}/dtk6multimedia/
%{_includedir}/dtk6multimediawidgets/
%{_libdir}/pkgconfig/dtk6multimedia.pc
%{_libdir}/cmake/dtk6multimedia/
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_dtk6multimedia.pri

%files -n dtk6ocr
%{_libdir}/libdtk6ocr.so.6*
%{_datadir}/libdtk6ocr/

%files -n dtk6ocr-devel
%{_libdir}/libdtk6ocr.so
%{_includedir}/dtk6ocr/
%{_libdir}/pkgconfig/dtk6ocr.pc
%{_libdir}/cmake/dtk6ocr/
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_dtk6ocr.pri

%files -n dtk6tablerecognizer
%{_libdir}/libdtk6tablerecognizer.so.6*
%{_datadir}/libdtk6tablerecognizer/

%files -n dtk6tablerecognizer-devel
%{_libdir}/libdtk6tablerecognizer.so
%{_includedir}/dtk6tablerecognizer/
%{_libdir}/pkgconfig/dtk6tablerecognizer.pc
%{_libdir}/cmake/dtk6tablerecognizer/
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_dtk6tablerecognizer.pri

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.0.5-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Use the libgomp runtime for OpenMP.
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.0.5-1
- Initial Fedora package of dtkmultimedia 6.0.5 with dtk6multimedia,
  dtk6ocr and dtk6tablerecognizer modules.
