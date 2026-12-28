# dde-desktop-comps packaging notes

Upstream: local Fedora DDE packaging (no upstream source repository)  
Source used by this spec: this repository's `dde-desktop-comps/` directory  
Spec: `dde-desktop-comps.spec` — packaged as `dde-desktop-comps 6.2.1-19`

This package is not a Deepin upstream component. It ships:

- the `dde-desktop` comps group XML, including `deepin-power-control`;
- a tiny local DNF repository containing that comps metadata;
- a `.repo` file that enables the local metadata repository.

COPR's Pulp storage cannot publish comps metadata, so the group metadata is
installed as a local repository instead. Install this package first, then:

```bash
sudo dnf groupinstall dde-desktop
```

The group has no versioned package entries; components can be updated
independently.
