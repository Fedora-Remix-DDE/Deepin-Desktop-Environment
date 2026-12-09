# treeland packaging notes

Upstream: https://github.com/Fedora-Remix-DDE/treeland-enhanced  
Source used by this spec: **Fedora Remix maintenance fork, not direct linuxdeepin upstream**  
Spec: `treeland.spec`

> **Not direct upstream / 非直接上游.** The source archive comes from
> `Fedora-Remix-DDE/treeland-enhanced`, a Fedora-oriented Treeland tree with
> the wlroots/waylib integration used by this Remix. It is not the direct
> `linuxdeepin/treeland` repository. The spec pins a commit from that fork.

Pinned commit: `6d1667974e8a8c4671284e4790103bf5bc5a8221` (`6d16679`),
packaged as `treeland 0.12.2-31.20261208git6d16679`.

## Fork delta

The fork carries the Fedora/Treeland work that upstream does not have:

- Vulkan/GLES2/Pixman renderer fallback chain and the Vulkan backend;
- XWayland popup anchoring, scene/native stack mirroring and
  override-redirect placement;
- fractional DPI handling for Electron/Chromium via XSETTINGS
  `Gdk/UnscaledDPI`;
- input-method key routing and per-session IME state;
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
