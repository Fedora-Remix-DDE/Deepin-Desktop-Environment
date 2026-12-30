%global commit 92b51680324e1dbebed28ae49ea2358a68c5d76b
%global shortcommit 92b5168
%global debug_package %{nil}

Name:           deepin-power-control
Version:        2.0.11
Release:        0.1.20261230git%{shortcommit}%{?dist}
Summary:        Deepin power mode management with power-profiles-daemon fallback
License:        GPL-3.0-or-later AND GPL-2.0-or-later
URL:            https://github.com/linuxdeepin/deepin-power-control
Source0:        https://github.com/Fedora-Remix-DDE/deepin-power-control/archive/%{commit}/%{name}-%{commit}.tar.gz

BuildRequires:  golang
BuildRequires:  make

Requires:       iw

%description
deepin-power-control manages the four DDE power modes (performance, balance,
saving and lowbat). It uses TLP when installed and tlp.service is active;
otherwise it falls back to the standard FreeDesktop power-profiles-daemon
D-Bus interface (org.freedesktop.UPower.PowerProfiles, with legacy
net.hadess.PowerProfiles compatibility) without reading or modifying tuned
configuration files. It also manages Wi-Fi adaptive power saving via iw.

%prep
%autosetup -n %{name}-%{commit}

%build
export GO111MODULE=on
export GOFLAGS="-mod=mod"
export GOPATH=%{_builddir}/gopath
export GOCACHE=%{_builddir}/gocache
mkdir -p out
CGO_ENABLED=0 go build -trimpath -buildmode=pie -o out/deepin-power-control ./cmd/deepin-power-control

%install
make install DESTDIR=%{buildroot} BIN_DIR=%{_bindir}

%check
export GO111MODULE=on
export GOFLAGS="-mod=mod"
export GOPATH=%{_builddir}/gopath
export GOCACHE=%{_builddir}/gocache
go test ./...

%files
%license LICENSES/GPL-3.0-or-later.txt LICENSES/GPL-2.0-or-later.txt
%doc README.md README.zh_CN.md docs/runtime-dependencies.md docs/third-party.md
%{_bindir}/deepin-power-control
%{_datadir}/deepin-power-control/
%dir %{_sysconfdir}/deepin-power-control
%config(noreplace) %{_sysconfdir}/deepin-power-control/config.yaml

%changelog
* Wed Dec 30 2026 mozixun <mozixun@fedoraproject.org> - 2.0.11-0.1.20261230git92b5168
- Rebase the power-profiles-daemon fallback onto upstream 2.0.11
  (ded47e96); include the restored device-idle configs and AMDI0010
  runtime PM fix. Update the license file list to the files shipped by
  2.0.11.

* Mon Dec 28 2026 mozixun <mozixun@fedoraproject.org> - 2.0.9-0.1.20261228git6467ac1
- Initial Fedora package.
- Add the power-profiles-daemon fallback when TLP is not installed or
  tlp.service is inactive.
