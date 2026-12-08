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

### `02-ddm-session-lifecycle.patch`
This is the independent upstream-lifecycle part of the fix:

- `DisplayManager::findUserByVt()` no longer defaults every unknown VT to the
  `dde` greeter.  The old unconditional fallback made
  `findTreelandUserByVt()` classify every Treeland VT as a greeter VT and send
  `switchToGreeter()` to the old compositor during login/logout VT changes.
- `Display::unlock()` only reports `loginFailed` when PAM authentication
  fails.  A correct password with no active session is not a wrong password;
  it must not make the greeter display "Password is incorrect".
- `Display::start()` starts the DDM socket server before Treeland, so Treeland
  cannot miss the greeter socket during startup and fall back to a standalone
  lock screen.

### `03-restart-treeland-on-logout.patch`
After the last Treeland user logs out, DDM must show the greeter on the
greeter VT instead of leaving the old user session as the active compositor
session.  `TerminateSession()` only kills the logind `session-N.scope`, while
`dde-shell`, `dde-session-daemon`, `dde-application-manager` and the rest of
DDE run under `user@UID.service`.

The logout sequence is:

- stop `treeland.service` **before** terminating the session, so the old
  compositor cannot paint its lock screen when `SessionRemoved` arrives;
- wait until `treeland.service` is really inactive;
- call logind `TerminateSession()`, then escalate to `TerminateUser()` and
  `KillUser(..., SIGKILL)` for any remaining processes;
- stop `user@UID.service` directly if it is still active;
- wait until the old logind session is gone and `user@UID.service` is no
  longer active/activating/deactivating;
- reset `treeland.service` failed/start-limit state, start a fresh Treeland
  on the greeter VT and wait for its socket connection.  `dde-seatd` does not
  broadcast `vtChanged` while no libseat client (Treeland) is attached, so
  DDM also queries and polls the real active VT instead of waiting only for
  that signal;
- ignore VT-driven `switchToGreeter()`/`switchToUser()` calls and
  login/autologin during teardown/restart, since no authentication has been
  attempted;
- skip the teardown and restart while the system is shutting down or
  rebooting.

For a logout initiated by DDE itself (for example
`SessionManager1.RequestLogout()`), DDM sees the session end and performs the
same teardown before starting Treeland.

Multi-user sessions are handled independently: each logging-out UID gets a
per-user `TerminateSession` -> `TerminateUser` -> `KillUser` -> `StopUnit`
teardown and its grouped VT is removed when that UID is gone.  Other UIDs are
neither killed nor blocked, and their VT switches are still processed.
Treeland itself is stopped/restarted only when the last opened Treeland
session is gone.

## Build notes

DDM is the recommended display manager for the DDE Wayland session. The
patches are Fedora VT integration and session-lifecycle fixes.
