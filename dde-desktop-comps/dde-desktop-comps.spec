Name:           dde-desktop-comps
Version:        6.2.1
Release:        19%{?dist}
Summary:        Group metadata for the Deepin Desktop Environment
License:        MIT
URL:            https://github.com/Fedora-DDE-Remix/Deepin-Desktop-Environment
Source0:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-desktop-comps/comps.xml
Source1:        https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-desktop-comps/dde-desktop-comps.repo
BuildArch:      noarch
BuildRequires:  createrepo_c

%description
This package carries the comps group metadata for the Deepin Desktop
Environment.  It installs a small local DNF repository and enables it, so
that dde-desktop can be installed with dnf groupinstall even though the COPR
Pulp repository itself cannot publish comps metadata.

%prep
%setup -q -T -c -n %{name}-%{version}
cp %{SOURCE0} comps.xml

%build
mkdir -p repo
createrepo_c --groupfile "$PWD/comps.xml" repo

%install
install -d %{buildroot}%{_datadir}/dde-desktop/comps-repo
cp -a repo/repodata %{buildroot}%{_datadir}/dde-desktop/comps-repo/
install -Dm644 %{SOURCE1} %{buildroot}%{_sysconfdir}/yum.repos.d/dde-desktop-comps.repo

%files
%{_datadir}/dde-desktop/comps-repo/
%config(noreplace) %{_sysconfdir}/yum.repos.d/dde-desktop-comps.repo

%changelog
* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-19
- Add deepin-power-control to the dde-desktop group so groupinstall
  always installs the power mode control helper.

* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-18
- Add dtk6multimedia and dtk6ocr to the dde-desktop group.

* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-17
- Add deepin-ocr to the dde-desktop group.

* Tue Dec 22 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-16
- Add deepin-manual to the dde-desktop group.

* Tue Dec 15 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-15
- Add deepin-calculator to the dde-desktop group.

* Fri Dec 11 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-14
- Add plasma-breeze, plasma-breeze-common and breeze-icon-theme-fedora to
  the dde-desktop group.

* Sun Dec 06 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-13
- Sync changelog wording with the packaged comps metadata; no functional
  change.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-12
- Use the Nirvana theme as the Deepin 25 default and keep the static
  Deepin wallpapers in the dde-desktop group.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-11
- Add the Deepin desktop theme and static wallpapers to the dde-desktop
  group.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-10
- Add wl-clipboard to the dde-desktop group.

* Wed Dec 02 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-9
- Require gnome-keyring in the dde-desktop group so the DDE network service
  can store agent-owned WiFi/VPN credentials through org.freedesktop.secrets.

* Tue Dec 01 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-8
- Require fedora-remix-logos in the dde-desktop group so the Fedora Remix
  branding assets are always installed.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-7
- Add xdg-desktop-portal-dde as the native DDE portal backend alongside
  the Fedora xdg-desktop-portal and GTK fallback packages.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-6
- Add plasma-discover with the PackageKit and Flatpak backends so the
  dde-desktop group provides graphical RPM and Flatpak management.

* Tue Nov 24 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-5
- Add cryfs and fuse for the dde-file-manager vault plugin.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-4
- Add deepin-music to the dde-desktop group.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-3
- Add dde-network-core, dcc-network-plugin, dock-network-plugin and
  deepin-screen-recorder to the dde-desktop group.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-2
- Add dde-grand-search to the dde-desktop group.

* Mon Nov 23 2026 mozixun <mozixun@fedoraproject.org> - 6.2.1-1
- Initial comps metadata carrier for dde-desktop.
