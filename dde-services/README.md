# dde-services packaging notes

- Upstream: https://github.com/linuxdeepin/dde-services
- Source used by this spec: **Fedora Remix fork**, pinned commit `fa9f2bf`
- Fork: https://github.com/Fedora-Remix-DDE/dde-services
- Spec: `dde-services.spec` — packaged as `dde-services 6.3.2-0.4.20261225gitfa9f2bf`

> **Snapshot + fork delta.** The spec fetches a pinned Fedora Remix fork
> commit instead of a version tag. The fork is based on upstream `master`
> `98ba3a6` (6.3.2 plus one i18n commit) and adds the GlobalShortcuts
> duplicate-trigger fix used by this Remix.

## 源码分支修复 / Source delta

修复来自基于 6.3.2 master 的 [`fa9f2bf`](https://github.com/Fedora-Remix-DDE/dde-services/commit/fa9f2bfd1bb6a31b0cb0c558323711ef427a3bcd)。
应用更换配置后，可能在同一次绑定请求中为新旧两个快捷键 ID 提交相同按键组合。
服务现在逐项处理冲突：旧 ID 已无活动会话时优先绑定新 ID，禁用旧记录，并返回成功绑定的项目。
其他活动会话持有的快捷键不会被抢占，单项冲突也不会再使整批绑定失败。

The fork commit `fa9f2bf` fixes `PortalShortcutManager` so a single Bind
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

## 补丁说明 / Patches

两个补丁都已合并到上游：[linuxdeepin/dde-services#260](https://github.com/linuxdeepin/dde-services/pull/260)。
Fedora Remix 分支变基到包含这些提交的上游版本后即可删除。

Both patches are merged upstream as
[linuxdeepin/dde-services#260](https://github.com/linuxdeepin/dde-services/pull/260)
and can be dropped once the Fedora Remix branch is rebased onto an upstream
version that has them.

### Patch0: [`01-shortcut-port-brightness-keys-to-output-manager-v2.patch`](01-shortcut-port-brightness-keys-to-output-manager-v2.patch)

亮度快捷键通过 `treeland_output_manager_v1`（版本 2）调节亮度，而当前 Treeland 只提供
`treeland_output_manager_v2`。每次按键都记录 `output manager v2 is unavailable`，亮度不变。
补丁将 `dde-shortcut-tool` 移植到 v2：先通过 `treeland_output_uuid_manager_v1` 取得输出的 uuid，
再创建 picture control；`result` 为 0 表示成功。步长、上下限和 OSD 不变。

The brightness keys used version 2 of `treeland_output_manager_v1`.
Treeland now only advertises `treeland_output_manager_v2`, a separate
interface, so every key press logged `TreelandBrightnessController: output
manager v2 is unavailable` and the brightness never changed. The patch
ports `dde-shortcut-tool` to v2: outputs are addressed by the uuid reported
by `treeland_output_uuid_manager_v1`, `result` 0 means success, and an
output that is not part of the desktop (`invalid_output`) is skipped. The
step, the limits and the OSD are unchanged. Needs treeland-protocols 0.8.0.

### Patch1: [`02-power-port-brightness-control-to-output-manager-v2.patch`](02-power-port-brightness-control-to-output-manager-v2.patch)

会话电源插件同样使用 v1 接口，启动时记录 `treeland brightness NOT available`，
节能模式开关都不会改变亮度。补丁将其移植到 v2，picture control 在收到 uuid 事件后创建；
收到 `invalid_output` 的控制对象会被丢弃，输出回到桌面时重新创建。熄屏使用
wlr-output-power-management，不受影响。

The session power plugin used the same v1 interface. It logged
`[Power::WL] Scrn: treeland brightness NOT available` at startup, and
turning the power saving mode on or off left the brightness alone. The
patch ports it to v2. Picture controls are created from the uuid events,
a control that reports `invalid_output` is dropped, and an output that
returns to the desktop gets a new one. The brightness of an output is
unknown until the compositor reports it, instead of 100. Screen blanking
uses wlr-output-power-management and is not affected.

## Build notes

The spec requires `deepin-power-control >= 2.0.6` to match the upstream Debian dependency.

The package provides DDE session services and the `DdeShortcutI18n` CMake
module. The source is the pinned Fedora Remix fork commit on top of upstream
master `98ba3a6` (6.3.2), plus the two patches above.
