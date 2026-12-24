# dde-wlroots packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/dde-wlroots-enhanced
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `dde-wlroots.spec`

> **Not direct upstream / 非直接上游.** This package consumes
> `Fedora-Remix-DDE/dde-wlroots-enhanced`, a Fedora-oriented fork of the
> wlroots tree used by Treeland. It is not the `linuxdeepin/dde-wlroots`
> repository. The fork carries the Fedora compatibility changes below and is
> pinned by commit in the spec.

Pinned commit: `29d22e79672d154f0c5f376998401e9bbc4f90b2` (`29d22e7`),
packaged as `dde-wlroots 0.20.2-13.20261224git29d22e7`.

## Fork delta

Release 13 将 Vulkan 规范/同步/生命周期修复归并回各自的 Vulkan 职责提交，
并恢复顶部独立的 seat 提交；新增实际启用的实例扩展查询、SYNC_FD 已信号化
（-1）处理、共享 render-buffer 图像的 SAMPLED usage 校验与桥接提交时间线回滚。
CMake 和 pkg-config 仍使用 `0.20.2`。
保留 Release 10 回移的 wlroots `40640950`，按客户端分别发布输出模式，修复副屏关闭期间有
新客户端连接、重新启用时触发断言的问题。RPM 另行应用的两个补丁只处理构建兼容性。

Besides the two build patches below, the fork carries the renderer work
Treeland needs:

- per-client output mode publication when re-enabling a head or adding a mode;
- Vulkan renderer specification/synchronization/lifetime fixes: explicit
  semaphore stage masks, producer-wait ordering, paired ownership/layout
  barriers, shared render-buffer image reuse (only when the image carries
  SAMPLED usage), SYNC_FD already-signaled handling, fail-closed
  synchronization, feature/extension enablement, actual enabled instance
  extension reporting and blocking stage-upload fallback;
- optional sampleable render buffers and the Qt Quick texture-sync bridge;
- DRM wait fences for cursor and libliftoff layer planes, plus a query
  for cursor `IN_FENCE_FD` support;
- clearing the two-pass blend image on first use;
- XWayland XEmbed focus handling and the association/map race fix;
- restoring stock pointer-grab replacement during drags (the popup-grab
  priority experiment was dropped in release 5 because it broke popup-based
  drop targets);
- rebased onto `linuxdeepin/dde-wlroots` master `eefd0ce` (Debian 0.20.2.3), including
  `_NET_WM_STATE` clearing and the ext-image-copy-capture/screencopy
  pause/resume work.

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
