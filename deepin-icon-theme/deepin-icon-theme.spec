Name:           deepin-icon-theme
Version:        2026.12.10
Release:        1%{?dist}
Summary:        Deepin icon themes

License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/deepin-icon-theme
Source0:        %{url}/archive/%{version}/deepin-icon-theme-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-icon-theme/01-hicolor-destdir.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/deepin-icon-theme/02-inherit-adwaita.patch
BuildArch:      noarch

BuildRequires:  make

Requires:       hicolor-icon-theme
# GTK 4 window controls ask for *-symbolic icon names that Bloom does not
# ship; bloom/index.theme now inherits Adwaita so those resolve to GNOME.
Requires:       adwaita-icon-theme

%description
Deepin icon themes provide the Bloom, Bloom Dark, Bloom Classic, Vintage
and hicolor icon sets used by the DDE desktop.

%prep
%autosetup -n deepin-icon-theme-%{version} -p1

%build
# Data-only icon package.

%install
%make_install PREFIX=%{_prefix}

%files
%license LICENSE
%doc README.md
%{_datadir}/icons/bloom/
%{_datadir}/icons/bloom-dark/
%{_datadir}/icons/bloom-classic/
%{_datadir}/icons/bloom-classic-dark/
%{_datadir}/icons/vintage/
%{_datadir}/icons/hicolor/

%changelog
* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 2026.12.10-1
- Update to 2026.12.10.
- Keep the hicolor DESTDIR and Bloom Adwaita-inheritance patches; upstream
  only bumps the icon data version.

* Wed Dec 09 2026 mozixun <mozixun@fedoraproject.org> - 2026.02.28-2
- Inherit Adwaita from Bloom so GTK 4 window buttons and the headerbar menu
  icon use GNOME's symbolic icons instead of Bloom's plain ones.
- GTK 4 window controls are GtkImages created with use-fallback=TRUE; the
  fallback expands window-maximize-symbolic to also try window-maximize, so
  Bloom (which ships no *-symbolic window/menu icons) replaced the GNOME
  glyphs.  Bloom also had no Adwaita in Inherits and Papirus is not
  installed, leaving no symbolic fallback at all.
- Adwaita is placed before Papirus because Papirus also ships these symbolic
  names and would otherwise win.  Other Deepin themes inherit Bloom and pick
  this up automatically.
- GTK 3 titlebar buttons come from the theme's own titlebutton PNGs and are
  unchanged.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 2026.02.28-1
- Initial Fedora package.
