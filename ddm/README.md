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

The patch therefore:

- uses logind `TerminateUser()` for the last single-mode Treeland session, so
  the whole per-user systemd manager is terminated, not just the logind session
  scope (it falls back to `TerminateSession()` when the UID cannot be resolved
  or another DDM session is active);
- waits for both the logind session and `user@UID.service` to disappear.  If
  the user manager does not exit, DDM escalates to `TerminateUser()`,
  `StopUnit("user@UID.service")` and finally `KillUnit(..., SIGKILL)`;
- keeps the UID blocked even after a fallback: if the greeter has to be
  restarted after 30 seconds, `login()` and autologin are still rejected until
  `user@UID.service` is really gone, so a new session can never be attached to
  the old, still-stopping manager;
- destroys the old grouped VT and restarts `treeland.service` after the user
  manager is gone (or after the 30-second fallback with logins still blocked);
- skips the wait and restart while the system is shutting down or rebooting.

For a logout initiated by DDE itself (for example
`SessionManager1.RequestLogout()`), the DDE shutdown target normally stops the
user manager; DDM still waits for it and escalates if it does not exit.  This
keeps the fix independent of changes to the `dde-session` package.

## Build notes

DDM is the recommended display manager for the DDE Wayland session. The
patches are Fedora VT integration and session-lifecycle fixes.
