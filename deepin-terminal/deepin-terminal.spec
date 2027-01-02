# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit 8ce6e2ea447f0c24e8b01cc02c7f630bc391a084
%global shortcommit 8ce6e2ea

Name:           deepin-terminal
Version:        6.6.0
Release:        5%{?dist}
Summary:        Terminal emulator for the Deepin desktop environment
License:        GPL-3.0-or-later AND BSD-3-Clause
URL:            https://github.com/linuxdeepin/deepin-terminal
Source0:        https://github.com/Fedora-Remix-DDE/deepin-terminal/archive/%{commit}/deepin-terminal-%{commit}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/2428437090392abb52d1c27c28afee6d4bb7d72e/deepin-terminal/01-chardet-detect-r-length.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6WidgetsPrivate)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Dtk6Widget)
BuildRequires:  cmake(lxqt2-build-tools)
BuildRequires:  qt6-linguist
BuildRequires:  pkgconfig(atspi-2)
BuildRequires:  pkgconfig(chardet)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(libutf8proc)
BuildRequires:  uchardet-devel

Requires:       hicolor-icon-theme
Recommends:     deepin-manual

%description
Deepin Terminal is a terminal emulator with workspace, multiple windows,
remote management and quake mode support.

%prep
%autosetup -n deepin-terminal-%{commit} -p1
sed -i 's|DDE;||' src/deepin-terminal.desktop

%build
export CMAKE_POLICY_VERSION_MINIMUM=3.5
%cmake -GNinja -DQT_VERSION_MAJOR=6 -DDTK_VERSION_MAJOR=6 \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cflags}" \
  -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG %{build_cxxflags}"
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/deepin-terminal
%{_datadir}/applications/deepin-terminal.desktop
%{_datadir}/deepin-terminal/
%{_datadir}/deepin-manual/manual-assets/application/deepin-terminal/
%{_datadir}/deepin-debug-config/deepin-debug-config.d/org.deepin.terminal.json
%{_datadir}/deepin-log-viewer/deepin-log.conf.d/org.deepin.terminal.json
%{_datadir}/dsg/configs/org.deepin.terminal/
%{_datadir}/icons/hicolor/scalable/apps/deepin-terminal.svg

%changelog
* Sat Jan 02 2027 mozixun <mozixun@fedoraproject.org> - 6.6.0-5
- Re-pin to Fedora-Remix-DDE/deepin-terminal fix/terminalwidget (8ce6e2ea),
  still based on upstream tag 6.6.0; keep Version at 6.6.0.
- Quote each dropped local file/URI with POSIX shell single-quote escaping
  and keep the trailing space, fixing spaces/quotes/metacharacters in
  paths dropped from dde-file-manager.
- Percent-encode OSC 7 working directory paths in the injected bash
  PROMPT_COMMAND and strip control characters from the OSC 0 title;
  handle empty/defaulted env values, merge PS0 with existing content,
  keep nested-shell OSC 7 cwd from being overwritten by /proc refreshes.
- Feed OSC 133;B prompt text to the scanner (custom PS1 fallback),
  send bulk paste/drop text directly without keyboard translation,
  reset focus reporting on RIS, and disconnect view signals before
  DTerminalWidget destruction.

* Fri Jan 01 2027 mozixun <mozixun@fedoraproject.org> - 6.6.0-4
- Re-pin to Fedora-Remix-DDE/deepin-terminal fix/terminalwidget (f63de8e0),
  still based on upstream tag 6.6.0; keep Version at 6.6.0.
- Fix bash OSC 133;B prompt suffix so no stray ']' is printed after PS1,
  and keep the default OSC 0 user@host:cwd title in the injected
  PROMPT_COMMAND.

* Fri Jan 01 2027 mozixun <mozixun@fedoraproject.org> - 6.6.0-3
- Re-pin to Fedora-Remix-DDE/deepin-terminal fix/terminalwidget (6ca79808),
  still based on upstream tag 6.6.0; keep Version at 6.6.0.
- Add IME cursor-rectangle updates (QInputMethod) and mouse-release
  inputMethod()->show(), full ?2026 frame deferral, OSC 7/133 bash shell
  integration, OSC 8 hyperlinks, Kitty/Sixel/iTerm2 images, Kitty
  keyboard/modifyOtherKeys, OSC color set/reset, OSC 52 read queries,
  mouse modifiers and initial focus reports.

* Fri Jan 01 2027 mozixun <mozixun@fedoraproject.org> - 6.6.0-2
- Pin Source0 to Fedora-Remix-DDE/deepin-terminal fix/terminalwidget
  (48a40287), based on upstream tag 6.6.0; keep Version at 6.6.0.
- Backport focused terminalwidget fixes: clear stale process cache on PTY
  exit, export COLORTERM=truecolor, fix 256-color 8-15 palette mapping,
  terminate OSC 52 on ST, wire bracketed paste/focus/mouse reporting,
  support OSC 22 pointer shapes, absorb DCS/APC/PM/SOS strings, restore
  version/XTVERSION/XTGETTCAP/DA responses, answer OSC 4/10/11/12 color
  queries, report pixel sizes via TIOCSWINSZ and CSI 14/16 t, and handle
  synchronized output/color-scheme mode probes.

* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 6.6.0-1
- Update to 6.6.0: the terminal widget is now self-developed and compiled
  directly into the main binary, removing the 3rdparty library install.
  Drop the obsolete prep sed and install cleanup commands.
- Add 01-chardet-detect-r-length.patch for Fedora libchardet's three-argument
  detect_r() signature.

* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-3
- Build with Clang, -O3, ThinLTO and ld.lld.
- Keep the final optimization level at -O3 instead of -O2.
* Sat Dec 12 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-2
- Rebuild against Qt 6.12.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.5.43-1
- Update to 6.5.43.
* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.42-3
- Add cmake(Qt6CorePrivate), required by Qt6 private components.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 6.5.42-2
- Use Fedora's pkgconfig(libutf8proc) name.

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 6.5.42-1
- Initial Fedora package.
