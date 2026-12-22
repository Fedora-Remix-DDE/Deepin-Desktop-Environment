Name:           dtk6ocr
Version:        6.0.5
Release:        1%{?dist}
Summary:        DTK OCR library, plugins and models

License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dtkmultimedia
Source0:        %{url}/archive/%{version}/dtkmultimedia-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/01-build-only-ocr.patch
Patch1:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/02-fedora-opencv-ncnn.patch
Patch2:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/dtkmultimedia/03-fix-shared-linker-flags.patch

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  pkgconfig(ncnn)
BuildRequires:  pkgconfig(opencv4)

%description
The DTK OCR module provides the Dtk::Ocr::DOcr plugin API, the built-in
PaddleOCR v2/v5 plugins and their ncnn models used by Deepin OCR and other
Deepin applications.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n dtkmultimedia-%{version} -p1

%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DDTK_VERSION=%{version} \
  -DDTK_OCR_ONLY=ON \
  -DBUILD_DOCS=OFF \
  -DBUILD_EXAMPLES=OFF \
  -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libdtk6ocr.so.6*
%{_datadir}/libdtk6ocr/

%files devel
%{_libdir}/libdtk6ocr.so
%{_includedir}/dtk6ocr/
%{_libdir}/pkgconfig/dtk6ocr.pc
%{_libdir}/cmake/dtk6ocr/
%{_qt6_archdatadir}/mkspecs/modules/qt_lib_dtk6ocr.pri

%changelog
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.0.5-1
- Initial Fedora package of the dtkmultimedia OCR module for deepin-ocr.
