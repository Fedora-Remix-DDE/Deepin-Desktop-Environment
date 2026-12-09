# dde-services packaging notes

Upstream: https://github.com/linuxdeepin/dde-services  
Source used by this spec: **Fedora Remix fork**, pinned commit `2983944`  
Fork: https://github.com/Fedora-Remix-DDE/dde-services  
Spec: `dde-services.spec` — packaged as `dde-services 6.2.2-0.5.20261209git2983944`

> **Snapshot + fork delta.** The spec fetches a pinned Fedora Remix fork
> commit instead of a version tag. The fork is based on linuxdeepin
> `f22b96b` and adds the GlobalShortcuts duplicate-trigger fix used by this
> Remix.

## Source delta

The fork commit `2983944` fixes `PortalShortcutManager` so a single Bind
request containing both a stale historical shortcut ID and the current ID with
the same trigger no longer fails as a request-wide
`Keybinding1.Error.Conflict`.

The request is resolved per shortcut:

- prefer the current Bind's newly declared ID when no live session owns the
  conflicting historical ID;
- persist the stale historical record as disabled;
- leave a trigger already owned by another live session untouched;
- return the successfully bound subset.

Regression coverage includes stale-history migration, two new IDs sharing a
trigger, and preserving a trigger owned by another live session.

## Build notes

The package provides DDE session services and the `DdeShortcutI18n` CMake
module. The source is the pinned Fedora Remix fork commit; the package carries
no local patches.
