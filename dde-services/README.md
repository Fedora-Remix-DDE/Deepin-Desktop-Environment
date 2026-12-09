# dde-services packaging notes

Upstream: https://github.com/linuxdeepin/dde-services  
Source used by this spec: linuxdeepin upstream, pinned snapshot commit `f22b96b`  
Spec: `dde-services.spec`

> **Snapshot, not a release tag.** The spec fetches a pinned linuxdeepin
> commit instead of a version tag until the next upstream release contains the
> fixes used by this Remix.

## Patches

### `01-fix-portal-shortcut-stale-id.patch`

Chrome/Electron derive GlobalShortcuts IDs from a per-profile UUID. When that
UUID changes, the old ID remains in the portal store and the application sends
both the old and the new ID with the same trigger. `dde-services` treated that
as a request-wide `Keybinding1.Error.Conflict`, so the new ID was never
persisted and the migration could not complete.

Resolve duplicate triggers per shortcut: prefer the current Bind's newly
declared ID when no live session owns the conflicting historical ID, persist
the historical record as disabled, and return the successfully bound subset.
A trigger already owned by another live session is left untouched.

## Build notes

The package provides DDE session services and the `DdeShortcutI18n` CMake
module. The source is the pinned linuxdeepin commit plus the local patch above.
