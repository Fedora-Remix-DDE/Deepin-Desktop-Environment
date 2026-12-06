# dde-seatd packaging notes

Upstream: https://github.com/linuxdeepin/dde-seatd  
Source used by this spec: direct linuxdeepin upstream (0.9.3)  
Spec: `dde-seatd.spec`

## Patches

### `01-hold-group-vt-fd.patch`
seatd normally opens the grouped VT only while switching it and then closes
the fd. systemd-logind uses the VT's open count to decide whether the VT is
busy; with the fd closed it starts `autovt@ttyN`/`kmsconvt` on the compositor
VT. TTYReset then restores kernel keyboard mode and re-enables VT switching,
so Alt+F4 can escape to another VT. The patch keeps the fd open for the
lifetime of the grouped VT and closes it on seat/group destruction.

## Build notes

This is a runtime correctness fix for Fedora's logind/kmscon combination. It
does not change the seatd protocol.
