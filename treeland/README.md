# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `c20ca71e1a2ba94677bbd29137e720f7188dcc94` (`c20ca71`),
packaged as `treeland 0.12.4-44.20261216gitc20ca71`.

The fork is rebased onto `linuxdeepin/treeland` master `f7a395844` (0.12.4).

## Fork delta

下列合成器改动来自 `treeland-enhanced` 分支。例如 `c20ca71` 在退出“显示桌面”时
只处理参与的窗口，并在焦点变化后重新验证激活目标，修复模态对话框已取消映射时的崩溃。
RPM 另行应用的补丁仅修正锁屏标志的备用资源地址。

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan/GLES2/Pixman renderer fallback chain and the Vulkan backend;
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

Treeland depends on `dde-wlroots-devel` and the DTK declarative/system
settings modules. It is the Wayland compositor for the DDE session; DDM starts
it for the greeter and the user session.
