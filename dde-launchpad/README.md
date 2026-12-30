# dde-launchpad packaging notes

- Upstream: https://github.com/linuxdeepin/dde-launchpad
- Source used by this spec: `Fedora-Remix-DDE/dde-launchpad-enhanced` branch `master`, rebased on upstream 6.3.3 (`778b3b20`) and pinned at `d9f245e`
- Spec: `dde-launchpad.spec`

## 源码分支修复 / Source delta

The fork commit `d9f245e` keeps the fullscreen page transition fix
([PR #892](https://github.com/linuxdeepin/dde-launchpad/pull/892)):
cached page snapshots are slid during the transition instead of moving the
live QML pages, avoiding animation jank.  Upstream 6.3.3 already includes the
GIO app info resource leak fix, search-icon truncation fix and other windowed
mode layout fixes.  The package carries no local patches.

The package provides the full-screen launcher and the dock launcher applet.
