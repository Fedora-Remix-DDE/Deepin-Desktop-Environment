# dde-services packaging notes

- Upstream: https://github.com/linuxdeepin/dde-services
- Source used by this spec: **Fedora Remix fork**, pinned commit `dac6ab5`
- Fork: https://github.com/Fedora-Remix-DDE/dde-services
- Spec: `dde-services.spec` — packaged as `dde-services 6.3.3-0.1.20261230gitdac6ab5`

> **Snapshot + fork delta.** The spec fetches a pinned Fedora Remix fork
> commit instead of a version tag. The fork is based on upstream `6.3.3`
> (`e3b3ccc`, including the output-manager-v2 brightness migration) and adds
> the GlobalShortcuts duplicate-trigger fix used by this Remix (PR #242).

## 源码分支修复 / Source delta

修复来自基于 6.3.3 的 [`dac6ab5`](https://github.com/Fedora-Remix-DDE/dde-services/commit/dac6ab56aacb9facf2618fdbd16cfb9eca5c8990)，
spec 没有另加补丁。应用更换配置后，可能在同一次绑定请求中为新旧两个快捷键 ID 提交相同按键组合。
服务现在逐项处理冲突：旧 ID 已无活动会话时优先绑定新 ID，禁用旧记录，并返回成功绑定的项目。
其他活动会话持有的快捷键不会被抢占，单项冲突也不会再使整批绑定失败。

The fork commit `dac6ab5` fixes `PortalShortcutManager` so a single Bind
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

The spec requires `deepin-power-control >= 2.0.6` to match the upstream Debian dependency.

The package provides DDE session services and the `DdeShortcutI18n` CMake
module. The source is the pinned Fedora Remix fork commit on top of upstream
tag `6.3.3` (`e3b3ccc`); the package carries no local patches.  Upstream
6.3.3 ports brightness keys and power-saving brightness control to
treeland-output-manager-unstable-v2, requiring `TreelandProtocols >= 0.8.0`.
