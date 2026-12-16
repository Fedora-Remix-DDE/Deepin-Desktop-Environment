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

## Patches

### `03-fix-logo-resource-url.patch`
The lock screen logo provider returned `:/dsg/logo.svg` as a Qt resource path.
Qt's QML image loader needs the `qrc:` scheme, so the logo was empty and the
greeter showed a blank mark. The patch uses `qrc:/dsg/icons/logo.svg`, which
exists in the installed resource bundle.

## Build notes

Treeland depends on `dde-wlroots-devel` and the DTK declarative/system
settings modules. It is the Wayland compositor for the DDE session; DDM starts
it for the greeter and the user session.
