# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global srcname dtkgui

Name:           dtk6gui
Version:        6.7.58
Release:        1%{?dist}
Summary:        Deepin Toolkit, GUI module for DDE look and feel
License:        LGPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dtkgui
Source0:        %{url}/archive/%{version}/%{srcname}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6ToolsTools)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Dtk6Core) >= %{version}
BuildRequires:  cmake(DtkBuildHelper)
BuildRequires:  cmake(TreelandProtocols)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libraw)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel

%description
Deepin Tool Kit (DtkGui) is the development graphical user interface library
for all C++/Qt development on Deepin.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%autosetup -n %{srcname}-%{version} -p1 -C

%build
%cmake -GNinja -DDTK5=OFF \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags} -fopenmp=libgomp -idirafter $(gcc -print-file-name=include)" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags} -fopenmp=libgomp -idirafter $(gcc -print-file-name=include)"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/libdtk6gui.so.6*
%{_libexecdir}/dtk6/DGui/

%files devel
%{_libdir}/libdtk6gui.so
%{_includedir}/dtk6/DGui/
%{_libdir}/cmake/Dtk6Gui/
%{_libdir}/pkgconfig/dtk6gui.pc
%{_qt6_archdatadir}/mkspecs/modules/*.pri

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.7.58-1
- Update to 6.7.58: detect the Deepin platform theme behind the portal
  platform theme through the application marker property.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-4
- Build with Clang, -O3, ThinLTO and ld.lld.
- Append GCC's include directory with -idirafter so omp.h resolves only after Clang's own intrinsic headers.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Add GCC's omp.h include directory for the libgomp OpenMP build.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Use the libgomp runtime for OpenMP.
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.7.57-1
- Update to 6.7.57 now that upstream has created the missing release tag.
- Switch the source archive back from the pinned 6.7.56 release commit to
  the normal version tag.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-2
- Rebuild against Qt 6.12.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 6.7.56-1
- Update to 6.7.56 from the upstream release commit 8bf397c7; upstream has
- not created a 6.7.56 tag for this module.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.7.55-1
- Update to 6.7.55.
* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.7.54-1
- Initial Fedora package (DTK 6.7.54, Qt 6 only).
