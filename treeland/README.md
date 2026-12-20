# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `90667b048deb235322ac4601bcc70aae165b6e10` (`90667b0`),
packaged as `treeland 0.12.5-52.20261220git90667b0`.

The fork is rebased onto `linuxdeepin/treeland` master `596e8d214` (0.12.5).

## Fork delta

Vulkan 和 GLES2 默认启用 Qt Quick 画布局部重绘，设置 `WAYLIB_DAMAGE=off` 可回退到完整绘制。
Release 48 跟进上游 0.12.5。按实际后端选择颜色保留、背景采样和同步路径，按输出维护
重绘历史。切换复制源时保留窗口归属，多屏配置部分失败时撤销已提交的改动。打包上游
新增的背光辅助程序和 udev 规则，继续静态链接 dde-wlroots 0.20.2-11 或更新版本。
Release 49 同步整理后的提交历史。Vulkan 后端增强 `b5861e5c9` 支持显式启用；
默认优先 Vulkan 并按设备能力回退的策略由 `9513f2139` 单独提供。Release 50 在该
默认策略中跳过 Vulkan API 低于 1.3 的 NVIDIA 设备（闭源驱动及 Nouveau/NVK），
继续回退 GLES2 或 Pixman；显式 `WLR_RENDERER=vulkan` 不受限制。
Release 51 在 Qt 6.12 上扩大有界几何识别（包括修饰/扩展描边、斜接、各向异性
缩放和曲线字形轮廓的曲线填充/描边，派生标准材质、无自定义顶点位移的
ShaderEffect、不透明 QML 矩形与无 alpha 标准纹理遮挡）、改用原生 scissor
清理、按损伤裁剪 batch/element 准备与提交、在 GLES2 与 Vulkan 上按需关闭
2D 深度目标并避免 GLES2 每次 pass 的阻塞 `glFinish()`；仍保留未知自定义几何、
有界背景效果和软件路径的回退。Release 52 为最终复核发布版本：源码树与 Release 51
相同（`90667b0`），重新确认 Qt 6.12.1 多屏/镜像/失败回滚、分数与整数缩放及安全前提下的
激进局部重绘状态，并重新触发 Fedora 45 双架构 COPR 构建。
RPM 另行应用的补丁仅修正锁屏标志的备用资源地址。

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan rendering for Qt Quick, selectable with `WLR_RENDERER=vulkan`;
- automatic renderer selection that prefers Vulkan, then hardware GLES2
  and finally Pixman, while honoring explicit overrides and skipping
  pre-1.3 NVIDIA devices on the automatic Vulkan path;
- per-output damage history, partial Qt Quick redraws on Vulkan and GLES2,
  Qt 6.12 bounded geometry/dynamic-texture tracking, damage-aware preparation
  and native scissored clears, plus recovery for texture imports, mirror
  dependencies and rejected planes;
- backend-specific backdrop textures and synchronization, mirror source
  changes that preserve window ownership, and rollback of rejected layouts;
- X11 layer and transient ordering using upstream's stacking helpers,
  oversized popup bounds and classification of untyped transient menus;
- fractional DPI handling for Electron/Chromium via XSETTINGS
  `Gdk/UnscaledDPI`;
- input-method key routing and per-session IME state;
- Show Desktop cancellation scoped to the windows it hid, with activation
  revalidation when modal dialogs or focus owners change;
- pointer-drag hover/release handling and drag-icon teardown tied to
  `wlr_drag_icon` rather than the client `wl_surface`;
- partial `ext-background-effect-v1` blur regions (release 31);
- CRTC mode resynchronisation after VT switches.

## 补丁说明 / Patches

### Patch0: [`03-fix-logo-resource-url.patch`](03-fix-logo-resource-url.patch)

把 `DSysInfo::distributionOrgLogo()` 的备用地址从 `:/dsg/logo.svg` 改为
`qrc:/dsg/icons/logo.svg`。当发行版没有提供透明标志时，QML 能找到内置 SVG，
避免锁屏或登录界面出现空白标志。

The lock screen now passes `qrc:/dsg/icons/logo.svg` instead of
`:/dsg/logo.svg` as the fallback to `DSysInfo::distributionOrgLogo()`.
If no transparent distribution logo is available, QML can load the
embedded SVG rather than leaving the greeter logo blank.

## Build notes

Treeland builds against `dde-wlroots-devel >= 0.20.2-11` and the DTK declarative/system
settings modules. The spec uses `pkgconfig(udev)` to locate the backlight helper
and rules directory. Treeland is the Wayland compositor for the DDE session; DDM starts
it for the greeter and the user session.
