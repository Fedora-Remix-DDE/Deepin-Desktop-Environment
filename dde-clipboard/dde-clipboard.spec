# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit f213fe0020b514ae9719faf378ff043004a3bcc8
%global shortcommit f213fe0

Name:           dde-clipboard
Version:        6.2.1
Release:        0.2.20261225git%{shortcommit}%{?dist}
Summary:        Clipboard history service for DDE
License:        GPL-3.0-or-later
URL:            https://github.com/LFRon/dde-clipboard-fix
Source0:        %{url}/archive/%{commit}/dde-clipboard-fix-%{commit}.tar.gz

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
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  gtest-devel
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6Tools)
BuildRequires:  cmake(DDEShell)
BuildRequires:  cmake(DdeTrayLoader)
BuildRequires:  pkgconfig(gio-qt6)

Requires:       dde-shell
Requires:       dde-tray-loader
Requires:       gio-qt-qt6

%description
dde-clipboard provides clipboard history, a clipboard daemon and the dock
clipboard plugin.

%prep
%autosetup -n dde-clipboard-fix-%{commit} -p1

%build
%cmake -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-clipboard
%{_bindir}/dde-clipboard-daemon
%{_prefix}/lib/dde-dock/plugins/libdock-clipboard-plugin.so
%{_datadir}/dde-dock/
%{_datadir}/dde-clipboard/
%{_datadir}/dbus-1/services/org.deepin.dde.Clipboard1.service
%{_datadir}/dbus-1/services/org.deepin.dde.ClipboardLoader1.service
%{_datadir}/dbus-1/services/org.deepin.dde.daemon.Clipboard1.service
%{_datadir}/dsg/configs/org.deepin.dde.clipboard/
%config(noreplace) %{_sysconfdir}/xdg/autostart/dde-clipboard.desktop
%{_userunitdir}/dde-clipboard.service
%{_userunitdir}/dde-clipboard-daemon.service

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-0.2.20261225gitf213fe0
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -Ofast.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-0.1.20261225gitf213fe0
- Follow the rebased LFRon fix/screenshot-copy branch at f213fe0, now
  based on upstream 6.2.1 with the Xwayland non-blocking pipe fix.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 6.2.0-0.1.20261216gitebb8ed3
- Rebase the LFRon fix/screenshot-copy branch onto the upstream 6.2.0
  tag.  Upstream 6.2.0 only bumps the version, so the Xwayland
  large-payload fix remains the single fork delta.
- Update to 6.2.0.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.1.39-7.20261203git6c11262
- Rebuild against Qt 6.12.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.1.39-6.20261203git6c11262
- Track the LFRon dde-clipboard-fix fix/screenshot-copy branch at commit
  6c11262 to deliver large screenshot payloads through non-blocking
  Xwayland selection pipes without truncation.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.39-5
- Add Qt6Test/gtest-devel for the unconditionally built unit tests.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.39-3
- Add Qt6Qml/Qt6Quick required by DDEShellConfig.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.1.39-2
- Add cmake(Qt6CorePrivate), required by Qt6 private components.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.1.39-1
- Initial Fedora package.
