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

The patch therefore separates the two problems:

- keeps the upstream logind `TerminateSession()` logout path, so DDE's
  `dde-session-manager.service` `ExecStopPost` and
  `dde-session-shutdown.target` still perform the ordered stop of the user
  services; DDM does not kill the whole user itself;
- records the logging-out UID, user name and logind session ID, and rejects
  `login()` / autologin only for that UID while the old logind session or
  `user@UID.service` is still active.  Other users are not blocked;
- destroys the old grouped VT and restarts `treeland.service` immediately when
  the last Treeland session ends, so the greeter is not held hostage by a slow
  or stuck user manager;
- retries `RestartUnit` once, falls back to asking the existing Treeland to
  show the greeter if the restart cannot be requested, and does the same if the
  VT switch does not complete within five seconds;
- skips the restart while the system is shutting down or rebooting.

For a logout initiated by DDE itself (for example
`SessionManager1.RequestLogout()`), DDM sees the same session end and applies
the same UID block and immediate greeter restart.  This keeps the fix
independent of changes to the `dde-session` package while avoiding any delay
before the greeter returns.

## Build notes

DDM is the recommended display manager for the DDE Wayland session. The
patches are Fedora VT integration and session-lifecycle fixes.
