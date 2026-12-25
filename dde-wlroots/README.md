# dde-wlroots packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/dde-wlroots-enhanced
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `dde-wlroots.spec`

> **Not direct upstream / 非直接上游.** This package consumes
> `Fedora-Remix-DDE/dde-wlroots-enhanced`, a Fedora-oriented fork of the
> wlroots tree used by Treeland. It is not the `linuxdeepin/dde-wlroots`
> repository. The fork carries the Fedora compatibility changes below and is
> pinned by commit in the spec.

Pinned commit: `48a227602a90b8eb2337794436ff84ab7a11b877` (`48a2276`),
packaged as `dde-wlroots 0.20.2-16.20261225git48a2276`.

## Fork delta

Release 16 将仓库 rebase 到 `linuxdeepin/dde-wlroots` `bb17fc4d`（在
`eefd0ce` / Debian 0.20.2.3 之上新增 `xwayland: add
wlr_xwayland_surface_set_allowed_actions`），直接采用上游新增的
`wlr_xwayland_surface_set_allowed_actions()`、`_NET_WM_ALLOWED_ACTIONS`
发布、`_NET_SUPPORTED` action atoms、未变化 mask 跳过和
override-redirect 属性清理；原有 10 个本地提交经 `git range-diff`
核对补丁内容不变。

Release 15 在 §40 回归后恢复的 `ca4ef69` 基线之上，重新加入经复审的 Vulkan 合规、
显式同步与资源生命周期修复，并按职责 amend 回 render-pass hazard、Qt 设备/实例特性、
纹理同步桥接三个提交。保留“客户端 DMA-BUF producer 以 GENERAL 交出内容”的布局约定，
不改写为可能丢弃首帧内容的 `UNDEFINED` 首次 acquire，也不重放共享 `VkImage` 的
ownership 重构。CMake 和 pkg-config 仍使用 `0.20.2`。
保留 Release 10 回移的 wlroots `40640950`，按客户端分别发布输出模式，修复副屏关闭期间有
新客户端连接、重新启用时触发断言的问题。RPM 另行应用的两个补丁只处理构建兼容性。

Besides the two build patches below, the fork carries the renderer work
Treeland needs:

- per-client output mode publication when re-enabling a head or adding a mode;
- optional sampleable render buffers and the Qt Quick texture-sync bridge;
- explicit semaphore signal stage masks, producer-fence waits before the
  ownership acquire barriers, post-submit state commits with timeline rollback,
  color-transform lifetime and LUT teardown cleanup;
- DMA-BUF fence export/import error paths, disjoint dedicated-memory handling,
  borrowed descriptor cleanup, plane-count and pixel-write bounds validation;
- queried timeline/synchronization2 and optional QRhi device features, plus the
  enabled instance-extension query used by QVulkanInstance adoption;
- blocking stage-upload fallback, sync-batch cleanup, signaled SYNC_FD export
  handling, and queue-idle waits before destroying render buffers shared with
  Qt/QRhi submissions;
- DRM wait fences for cursor and libliftoff layer planes, plus a query
  for cursor `IN_FENCE_FD` support;
- clearing the two-pass blend image on first use;
- XWayland XEmbed focus handling and the association/map race fix;
- restoring stock pointer-grab replacement during drags (the popup-grab
  priority experiment was dropped in release 5 because it broke popup-based
  drop targets);
- rebased onto `linuxdeepin/dde-wlroots` master `bb17fc4d` (Debian 0.20.2.3
  plus the XWayland allowed-actions API), retaining `_NET_WM_STATE` clearing
  and the ext-image-copy-capture/screencopy pause/resume work.

## 补丁说明 / Patches

### Patch0: [`01-relax-pixman.patch`](01-relax-pixman.patch)

将 CMake 的 `pixman-1` 最低版本从 0.46.4 调整为 0.46.2。DRM 后端使用的接口在
0.46.2 中已具备，避免在满足实际接口需求的 Fedora 45 构建环境中被版本检查拦截。

The DRM backend uses APIs already available in pixman 0.46.2. Lowering
the CMake pkg-config check from 0.46.4 to 0.46.2 lets Fedora 45 build
wlroots with that version.

### Patch1: [`02-pnpids-no-heredoc.patch`](02-pnpids-no-heredoc.patch)

DRM 的 `gen_pnpids.sh` 用 `printf` 输出 C 代码框架，直接调用 `gen_pnps` 生成厂商编号表。
避免 here-document 中的命令替换和生成器争用标准输入，导致 mock 构建时 `cat` 失败。

`gen_pnpids.sh` generated C code through a here-document whose command
substitution shared stdin with the here-document. Under the RPM build shell
the generated text was consumed twice and `cat` failed. The patch emits the
same source with `printf`, making the generator deterministic in mock.

## Build notes

This is a build-time dependency of Treeland. It installs only headers and the
static library needed by Treeland; it is not a runtime desktop component.
