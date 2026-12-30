# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

Name:           dde-calendar
Version:        6.6.16
Release:        1%{?dist}
Summary:        Calendar application for the Deepin desktop environment

License:        LGPL-3.0-or-later AND LGPL-2.0-or-later AND GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-calendar
Source0:        %{url}/archive/%{version}/dde-calendar-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  systemd-rpm-macros
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  qt6-linguist
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Sql)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Core)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(Dtk6Gui)
BuildRequires:  pkgconfig(libical)

Requires:       dde-api
Requires:       deepin-qt6integration
Requires:       dtk6widget
Requires:       hicolor-icon-theme
Recommends:     deepin-manual

%description
DDE Calendar is a daily planner for the Deepin desktop environment.  It
combines a calendar view with events, reminders and a small calendar service.

%prep
%autosetup -n dde-calendar-%{version} -p1

%build
%cmake -GNinja \
  -DWITH_AIASSISTANT_PLUGIN=OFF \
  -DBUILD_TESTING=OFF \
  -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir} \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DCMAKE_C_FLAGS_RELWITHDEBINFO:STRING="-DNDEBUG %{build_cflags} -g" \
  -DCMAKE_CXX_FLAGS_RELWITHDEBINFO:STRING="-DNDEBUG %{build_cxxflags} -g"
%cmake_build

%install
%cmake_install

%post
%systemd_user_post dde-calendar.service com.dde.calendarserver.calendar.service com.dde.calendarserver.calendar.timer

%preun
%systemd_user_preun dde-calendar.service com.dde.calendarserver.calendar.service com.dde.calendarserver.calendar.timer

%postun
%systemd_user_postun_with_restart dde-calendar.service com.dde.calendarserver.calendar.service com.dde.calendarserver.calendar.timer

%files
%license LICENSE
%doc README.md
%{_bindir}/dde-calendar
%{_libexecdir}/deepin-daemon/dde-calendar-service
%{_userunitdir}/dde-calendar.service
%{_userunitdir}/com.dde.calendarserver.calendar.service
%{_userunitdir}/com.dde.calendarserver.calendar.timer
%{_datadir}/applications/dde-calendar.desktop
%{_datadir}/dbus-1/services/com.deepin.Calendar.service
%{_datadir}/dbus-1/services/com.deepin.dataserver.Calendar.service
%{_datadir}/metainfo/org.deepin.calendar.metainfo.xml
%{_datadir}/dde-calendar/
%{_datadir}/deepin-manual/manual-assets/application/dde-calendar/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/org.deepin.dde.calendar.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/dde-calendar.json
%{_datadir}/dsg/configs/org.deepin.dde.calendar/
%config(noreplace) %{_sysconfdir}/xdg/autostart/dde-calendar-service.desktop

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.6.16-1
- Update to 6.6.16: lunar date display/recurrence and reminder fixes,
  calendar service 12/24-hour format sync, account name handling, and
  DDE-only service autostart.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Use RelWithDebInfo with explicit release flags instead of the upstream Release block, avoiding -ffile-prefix-map and the empty debugsource package.
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-2
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -O2.
* Tue Dec 15 2026 mozixun <mozixun@fedoraproject.org> - 6.6.13-1
- Update to 6.6.13.

* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.6.11-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.6.11-1
- Update to 6.6.11.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.6.9-1
- Initial Fedora package.
