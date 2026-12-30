Name:           deepin-gtk-theme
Version:        26.12.30
Release:        1%{?dist}
Summary:        Deepin GTK themes

License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/deepin-gtk-theme
Source0:        %{url}/archive/%{version}/deepin-gtk-theme-%{version}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-Remix-DDE/Deepin-Desktop-Environment/refs/heads/main/deepin-gtk-theme/01-fsf-address.patch
BuildArch:      noarch

BuildRequires:  make

Requires:       deepin-icon-theme

%description
Deepin GTK themes provide the light and dark GTK theme used by Deepin
applications and GTK applications on the DDE desktop.

%prep
%autosetup -n deepin-gtk-theme-%{version} -p1

%build
# Data-only theme package.

%install
%make_install PREFIX=%{_prefix}

%files
%license LICENSE
%doc README.md
%{_datadir}/themes/deepin/
%{_datadir}/themes/deepin-dark/

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 26.12.30-1
- Update to 26.12.30. Upstream includes the GTK3 default title bar
  button sizing and maximized restore-icon fixes from PR #169, so
  02-headerbar-default-decoration.patch and
  03-maximized-restore-button.patch are dropped. Keep 01-fsf-address.patch.

* Wed Dec 16 2026 mozixun <mozixun@fedoraproject.org> - 25.3.7-4
- Show the restore icon on maximized GTK 3 windows in both light and dark themes.

* Fri Dec 04 2026 mozixun <mozixun@fedoraproject.org> - 25.3.7-3
- Scope the .default-decoration right-side margin reset to default
  client-side titlebars instead of applying it to every headerbar.
  Regular GTK headerbars keep the theme's original flush close-button
  alignment, while default titlebars still avoid overflow.

* Fri Dec 04 2026 mozixun <mozixun@fedoraproject.org> - 25.3.7-2
- Let GTK3 default client-side titlebars use the theme's normal headerbar
  button sizing instead of the compact .default-decoration override.
  Flutter/GTK apps now get the theme's 40px window buttons instead of
  16px buttons, and the close button stays inside the titlebar after the
  negative right margin is removed.

* Sun Nov 22 2026 mozixun <mozixun@fedoraproject.org> - 25.3.7-1
- Initial Fedora package.
