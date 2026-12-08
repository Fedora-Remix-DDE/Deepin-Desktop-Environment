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
After the last Treeland user logs out, DDM must show the greeter on the
greeter VT instead of leaving the old user session as the active compositor
session.  Restarting Treeland too early is not enough: `TerminateSession()`
only kills the logind `session-N.scope`, while `dde-shell`,
`dde-session-daemon`, `dde-application-manager` and the rest of DDE run under
`user@UID.service`.  If the next login starts while that user manager is still
processing the old stop jobs, systemd rejects the new `dde-session.target`
start job because `dde-session-pre.target`/`dde-shell` still have stop jobs
queued.

The patch therefore fully tears down the old user before restarting Treeland:

- calls logind `TerminateSession()` first, so DDE's
  `dde-session-manager.service` `ExecStopPost` and
  `dde-session-shutdown.target` can stop the user services in order;
- after a short grace period escalates to logind `TerminateUser()`, then
  `KillUser(..., SIGKILL)` for any remaining processes;
- stops `user@UID.service` directly if it is still active afterwards;
- waits until the old logind session is gone and `user@UID.service` is no
  longer active/activating/deactivating;
- only then destroys the old grouped VT and restarts `treeland.service`, so
  the new greeter never appears while the old user manager is still around;
- ignores login and autologin during teardown/restart instead of reporting a
  password failure, because no authentication has been attempted;
- skips the teardown and restart while the system is shutting down or
  rebooting.

For a logout initiated by DDE itself (for example
`SessionManager1.RequestLogout()`), DDM sees the session end, performs the
same forced teardown, and only then restarts Treeland.  The greeter therefore
appears only after the old user manager is really gone.

## Build notes

DDM is the recommended display manager for the DDE Wayland session. The
patches are Fedora VT integration and session-lifecycle fixes.
