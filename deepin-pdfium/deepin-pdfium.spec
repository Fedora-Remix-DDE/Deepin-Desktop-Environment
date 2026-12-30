# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           deepin-pdfium
Version:        1.6.0
Release:        1%{?dist}
Summary:        PDF rendering library based on PDFium
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/deepin-pdfium
Source0:        %{url}/archive/%{version}/deepin-pdfium-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-pdfium/01-add-cstdint-textstr.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  pkgconfig(chardet)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(openssl)

%description
deepin-pdfium is a PDF rendering library based on the bundled PDFium engine,
used by the DDE file manager and document applications.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n deepin-pdfium-%{version} -p1

%build
%cmake -GNinja -DVERSION=%{version}
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libdeepin-pdfium.so.1*

%files devel
%{_includedir}/deepin-pdfium/
%{_libdir}/libdeepin-pdfium.so
%{_libdir}/pkgconfig/deepin-pdfium.pc
%{_libdir}/cmake/deepin-pdfium/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 1.6.0-1
- Update to 1.6.0: self-developed C++17 PDF engine replaces the bundled
  PDFium source tree. Drop the old Clang partition-allocator sed and the
  fileIdentifier/imageObjectRects backport patch, which are now provided
  by the upstream engine.
- Add fontconfig and OpenSSL build dependencies from the new CMake checks.
- Add 01-add-cstdint-textstr.patch: include <cstdint> in the new
  textstr.cpp so Clang finds uint32_t (GCC pulled it in transitively).

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 1.5.8-5
- Build with Clang, -O3, ThinLTO and ld.lld.
- Replace the non-constant upstream log2(SYSTEMPAGESIZE) partition-page
  shift with __builtin_ctz(SYSTEMPAGESIZE) so Clang accepts the
  constexpr initializers.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 1.5.8-4
- Build with Clang, -O3, ThinLTO and ld.lld.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 1.5.8-3
- Rebuild against Qt 6.12.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 1.5.8-2
- Backport fileIdentifier() and imageObjectRects() for deepin-reader 6.6.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 1.5.8-1
- Initial Fedora package.
