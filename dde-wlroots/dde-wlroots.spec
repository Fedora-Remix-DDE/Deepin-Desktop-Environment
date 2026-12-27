# Build with Clang, -O3, ThinLTO and ld.lld.
%global toolchain clang
%global _general_options -O3 -fuse-ld=lld %{?_lto_cflags} -fexceptions -g -grecord-gcc-switches -pipe -Wno-unused-command-line-argument
%global _clang_extra_ldflags -fuse-ld=lld %{?_lto_cflags}

%global commit 48a227602a90b8eb2337794436ff84ab7a11b877
%global shortcommit 48a2276
%global debug_package %{nil}

Name:           dde-wlroots
Version:        0.20.2
Release:        17.20261225git%{shortcommit}%{?dist}
Summary:        Static wlroots build for Treeland and Waylib
License:        MIT AND (Apache-2.0 OR LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only)
URL:            https://github.com/Fedora-Remix-DDE/dde-wlroots-enhanced
Source0:        %{url}/archive/%{commit}/dde-wlroots-enhanced-%{commit}.tar.gz
Patch0:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-wlroots/01-relax-pixman.patch
Patch1:         https://raw.githubusercontent.com/Fedora-DDE-Remix/Deepin-Desktop-Environment/refs/heads/main/dde-wlroots/02-pnpids-no-heredoc.patch

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(wayland-server) >= 1.26.0
BuildRequires:  pkgconfig(wayland-client) >= 1.26.0
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.49
BuildRequires:  pkgconfig(libdrm) >= 2.4.134
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(pixman-1) >= 0.46.2
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libseat) >= 0.2.0
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(hwdata)
BuildRequires:  pkgconfig(libinput) >= 1.19.0
BuildRequires:  pkgconfig(libliftoff) >= 0.4.0
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm) >= 17.1.0
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(xwayland)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-dri3)
BuildRequires:  pkgconfig(xcb-present)
BuildRequires:  pkgconfig(xcb-render)
BuildRequires:  pkgconfig(xcb-renderutil)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xcb-xinput)
BuildRequires:  pkgconfig(xcb-composite)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-res)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xcb-errors)
BuildRequires:  glslang

%description
dde-wlroots is a statically linked build of wlroots 0.20.2 maintained for
Treeland and Waylib.  It ships only a static archive, headers and pkg-config
metadata; Treeland links the archive into its own shared objects, so this
package is a build-time dependency and has no runtime payload.

%package devel
Summary:        Development files for the static dde-wlroots build
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers, the static libdde-wlroots.a archive and pkg-config metadata used to
build Treeland and Waylib.  There is no dde-wlroots shared library.

%prep
%autosetup -n dde-wlroots-enhanced-%{commit} -p1

%build
%cmake -GNinja
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md

%files devel
%{_includedir}/wlr/
%{_includedir}/wlr-layer-shell-unstable-v1-protocol.h
%{_includedir}/wlr-output-power-management-unstable-v1-protocol.h
%{_libdir}/libdde-wlroots.a
%{_libdir}/pkgconfig/dde-wlroots.pc

%changelog
* Sun Dec 27 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-17.20261225git48a2276
- Build with Clang, -O3, ThinLTO and ld.lld.
* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-16.20261225git48a2276
- Rebase onto linuxdeepin/dde-wlroots bb17fc4d (0.20.2.3 plus the XWayland
  allowed-actions API): adopt wlr_xwayland_surface_set_allowed_actions,
  _NET_WM_ALLOWED_ACTIONS publishing, action atoms in _NET_SUPPORTED,
  unchanged-mask skipping and override-redirect property removal.
- Keep all 10 local renderer/output/seat/XWayland commits; git range-diff
  verified every patch unchanged. Rebuild dde-wlroots locally (331/331
  targets) and verify the Fedora pixman and PNP-ID patches apply cleanly.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-15.20261225git295b0b6
- Re-apply the audited Vulkan specification, synchronization and lifetime
  fixes on top of the verified ca4ef69 baseline, distributed back into the
  render-pass hazard, Qt device/instance feature and texture-sync bridge
  commits. Keep the client DMA-BUF GENERAL layout assumption and existing
  ownership model instead of the content-discarding first-acquire rewrite.
- Set explicit signal stage masks and wait producer fences on the stage
  submission before ownership acquire barriers; commit layout/ownership and
  timeline points only after successful submission, with rollback, semaphore
  and staging cleanup on failure.
- Harden DMA-BUF fence export/import, disjoint dedicated allocation, borrowed
  descriptor cleanup, plane-count and damage bounds validation, color-transform
  lifetime/LUT teardown, device feature/extension probing and the enabled
  instance-extension query used by QVulkanInstance adoption.
- Fall back to blocking stage uploads when the Qt async bridge is disabled,
  clear qt_content_synced on aborted/failed sync batches, treat signaled
  SYNC_FD exports (-1) as complete, and wait for queue idle before destroying
  render buffers shared with Qt/QRhi submissions.

* Fri Dec 25 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-14.20261225gitca4ef69
- Restore the pre-audit ca4ef69 Vulkan renderer tree after the section 40
  specification/synchronization rewrite caused desktop rendering regressions.
- Keep the sampleable render-buffer and Qt Quick texture-sync bridge
  baseline that the restored Treeland tree is built and tested against.

* Thu Dec 24 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-13.20261224git29d22e7
- Distribute the Vulkan specification, synchronization and lifetime
  fixes into their respective Vulkan commits and restore the independent
  seat pointer-grab commit at the top of the history.
- Expose the actual enabled instance extensions for QVulkanInstance
  adoption, handle already-signaled SYNC_FD export (-1), require SAMPLED
  usage before sharing a render-buffer image with sampled textures, and
  roll back the timeline on bridge submission failure.

* Thu Dec 24 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-12.20261224gitf73d1a9
- Harden the Vulkan renderer against Vulkan-Docs and Qt 6.12.1:
  explicit semaphore stage masks and producer-wait ordering, ownership
  and layout barrier pairing, shared render-buffer image lifetime,
  fail-closed sync/fence handling, feature/extension enablement, and
  error-path cleanup.
- Fall back to a blocking stage upload when the Qt/QRhi async staging
  bridge is unavailable.

* Fri Dec 18 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-11.20261218gitca4ef69
- Track dde-wlroots-enhanced ca4ef69, rebased onto linuxdeepin/dde-wlroots
  eefd0ce (Debian 0.20.2.3). The library version remains 0.20.2.

* Fri Dec 18 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-10.20261218gitc910c22
- Track dde-wlroots-enhanced c910c22.
- Backport wlroots 40640950: publish missing modes per client when a
  disabled head is enabled again or gains a new mode.

* Sun Dec 13 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-9.20261213git9bb37ab
- Track dde-wlroots-enhanced 9bb37ab.
- Apply the output state wait timeline to the cursor plane and accepted
  libliftoff layer planes, so compositor-rendered cursor and layer content is
  fenced by the same submission as the primary plane.
- Expose wlr_output_cursor_in_fence_supported() for compositors that need to
  keep cursor content updates synchronous when the cursor plane has no
  IN_FENCE_FD.

* Thu Dec 10 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-8.20261210git8cb7f1e
- Track dde-wlroots-enhanced 8cb7f1e, rebased onto linuxdeepin/dde-wlroots
  master 79eac1c.
- Pick up upstream _NET_WM_STATE clearing when clients drop states from the
  property, plus ext-image-copy-capture and screencopy pause/resume support.
- Keep the local Vulkan renderer work, the XWayland XEmbed focus fix, and
  stock pointer-grab replacement during drags.
- Verified the rebased tree against the Fedora 45 pixman and PNP-ID build
  patches.

* Mon Dec 07 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-7.20261207git9df3c9c
- Track dde-wlroots-enhanced 9df3c9c.  Align the Vulkan renderer's
  first-acquire and ownership paths with the Vulkan specification.
- Start the first render-buffer acquire from UNDEFINED (the image is
  created with that layout and the first use overwrites it); keep
  GENERAL for later acquires.
- Start the first DMA-BUF readback from GENERAL, matching the producer's
  layout.  PREINITIALIZED is only valid for linear tiling.
- Skip the FOREIGN ownership round-trip for textures imported from the
  renderer's own render buffers; they are already graphics-owned.  Client
  DMA-BUF textures keep the FOREIGN round-trip.
- Clear the two-pass blend image on first use so uninitialized 16F
  NaN/inf values cannot contaminate otherwise opaque output.
- This release supersedes 6.

* Sat Dec 05 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-6.20261205git3898363
- Track dde-wlroots-enhanced 3898363, which folds stock pointer-grab
  replacement into upstream and drops the local restore patch.

* Sat Dec 05 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-5.20261205git7346ac0
- Drop the drag-grab priority patch.  Keeping the drag pointer grab while
  an xdg-popup requests a grab moved the drag target focus onto the popup
  surface, so popup-based drop targets (dde-shell dock/tray) reported the
  drop as not allowed.  Restore stock pointer grab replacement and let the
  compositor end a drag whose release was consumed by another grab.

* Sat Dec 05 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-4.20261205git7346ac0
- Preserve drag pointer/keyboard/touch grabs when an xdg-popup grab is
  requested during a drag.  Ending the popup grab no longer resets the
  seat to the default grab and strands the drag without a release/drop.
- End only the grabs owned by an xdg-popup grab.

* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-3.20261203git7346ac0
- Track the latest dde-wlroots-enhanced master for the Vulkan/Qt Quick
  texture bridge and sampleable Vulkan render buffers required by the
  updated Treeland.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-2.20261126git554d1a8
- Track the Fedora-DDE-Remix dde-wlroots-enhanced master branch.

* Mon Nov 30 2026 mozixun <mozixun@fedoraproject.org> - 0.20.2-1.20261126gitb750eff
- Package the dde-wlroots static wlroots build split out of Treeland.
- Relax the pixman version check for Fedora 45's pixman 0.46.2.
