Name:           deepin-ocr
Version:        6.6.2
Release:        1%{?dist}
Summary:        OCR service and viewer for the Deepin desktop environment

License:        GPL-3.0-or-later AND LGPL-3.0-or-later AND CC-BY-4.0 AND CC0-1.0 AND MIT
URL:            https://github.com/linuxdeepin/deepin-ocr
Source0:        %{url}/archive/%{version}/deepin-ocr-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/deepin-ocr/01-drop-unused-inferenceengine.patch

BuildRequires:  cmake
BuildRequires:  gcc-c++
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

%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix}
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
* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.2-1
- Initial Fedora package based on the 6.6.2 upstream tag.
