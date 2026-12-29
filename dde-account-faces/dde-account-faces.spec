Name:           dde-account-faces
Version:        1.0.19
Release:        2%{?dist}
Summary:        Default account avatar images for DDE
License:        GPL-3.0-or-later
URL:            https://github.com/linuxdeepin/dde-account-faces
Source0:        %{url}/archive/%{version}/dde-account-faces-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  make

Requires:       accountsservice

%description
dde-account-faces provides the default user avatar images used by
AccountsService and the DDE account settings.

%prep
%autosetup -n dde-account-faces-%{version} -p1

%build
%make_build

%install
%make_install PREFIX=%{_var}
# dde-daemon gives this path to users that have not chosen an avatar. The
# Debian package creates it in its postinst, with update-alternatives.
ln -s animal/raccoon.png %{buildroot}%{_var}/lib/AccountsService/icons/default

%check
test -f %{buildroot}%{_var}/lib/AccountsService/icons/default

%files
%license LICENSE
%doc README.md
%{_var}/lib/AccountsService/icons/*

%changelog
* Tue Dec 29 2026 jhenrique09 <22119113+jhenrique09@users.noreply.github.com> - 1.0.19-2
- Add the default avatar that dde-daemon gives to users without one

* Sat Nov 21 2026 mozixun <mozixun@fedoraproject.org> - 1.0.19-1
- Initial Fedora package.
