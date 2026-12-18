# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `b8595c979ae9a69d3ac3a3386575bd6914e5711b` (`b8595c9`),
packaged as `treeland 0.12.4-47.20261218gitb8595c9`.

The fork is rebased onto `linuxdeepin/treeland` master `f7a395844` (0.12.4).

## Fork delta

Vulkan 和 GLES2 默认启用 Qt Quick 画布局部重绘，设置 `WAYLIB_DAMAGE=off` 可回退到完整绘制。
Release 46 修复分数缩放下宽模糊区域导致的 GLES2 切换分辨率卡死。两端在多屏配置部分
失败时撤销已生效的改动。静态链接的 dde-wlroots 还修复了副屏重新启用时的断言崩溃。
Release 47 沿用同一份 Treeland 源码，使用跟进上游后的 dde-wlroots `ca4ef69` 重新构建。
RPM 另行应用的补丁仅修正锁屏标志的备用资源地址。

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan/GLES2/Pixman renderer fallback chain and the Vulkan backend;
- per-output damage history, partial Qt Quick redraws on Vulkan and GLES2,
  and recovery for texture imports, mirror dependencies and rejected planes;
- private GLES2 backdrop textures and rollback of rejected output layouts;
- X11 scene/native stack mirroring, popup bounds and X11 window-type
  classification;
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
settings modules. It is the Wayland compositor for the DDE session; DDM starts
it for the greeter and the user session.
