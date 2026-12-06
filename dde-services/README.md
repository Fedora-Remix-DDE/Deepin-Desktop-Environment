# dde-services packaging notes

Upstream: https://github.com/linuxdeepin/dde-services  
Source used by this spec: linuxdeepin upstream, pinned snapshot commit `f22b96b`  
Spec: `dde-services.spec`

> **Snapshot, not a release tag.** The spec fetches a pinned linuxdeepin
> commit instead of a version tag until the next upstream release contains the
> fixes used by this Remix.

## Build notes

The package provides DDE session services and the `DdeShortcutI18n` CMake
module. It has no local patches; the pinned commit is the only delta.
