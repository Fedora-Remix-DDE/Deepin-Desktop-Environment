# ddm packaging notes

Upstream: https://github.com/linuxdeepin/ddm  
Source used by this spec: direct linuxdeepin upstream (0.5.0)  
Spec: `ddm.spec`

## Patches

### `01-fedora-kmscon-conflict.patch`
Fedora can run `kmsconvt@ttyN` as the autovt on the display-manager VT. DDM
only conflicted with `getty@ttyN`, so both could own the VT. The patch adds
`kmsconvt@tty${DDM_INITIAL_VT}.service` to `Conflicts=` and `After=`, matching
Fedora's console stack.

### `02-restart-treeland-on-logout.patch`
After the last user logs out, the greeter must run Treeland on the greeter VT,
not on the user's old VT. The patch restarts `treeland.service` on the greeter
VT and keeps the DDM socket server alive so the new Treeland process
reconnects and receives `ShowGreeter`. This prevents the next login from
inheriting a stale grouped VT.

## Build notes

DDM is the recommended display manager for the DDE Wayland session. The
patches are Fedora VT integration and session-lifecycle fixes.
