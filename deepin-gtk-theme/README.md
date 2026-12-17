# deepin-gtk-theme packaging notes

Upstream: https://github.com/linuxdeepin/deepin-gtk-theme  
Source used by this spec: direct linuxdeepin upstream (25.3.7)  
Spec: `deepin-gtk-theme.spec`

## 补丁说明 / Patches

### Patch0: [`01-fsf-address.patch`](01-fsf-address.patch)

将明暗两套 GNOME Shell CSS 许可证注释中的旧 FSF 邮寄地址换为 GNU 许可证网址，
消除 rpmlint 的过期地址提示。仅修改注释，许可证条款和主题样式不变。

Both GNOME Shell stylesheets now point to the GNU licenses URL instead
of the old FSF postal address. This clears the rpmlint warning without
changing the license terms or the rendered theme.

### Patch1: [`02-headerbar-default-decoration.patch`](02-headerbar-default-decoration.patch)

GTK 3 自动生成的标题栏把窗口按钮压得过小，关闭按钮还可能被右边缘裁切。
补丁删除 `.default-decoration` 对按钮最小尺寸和间距的覆盖，只把这类标题栏右侧按钮组的
负边距归零。应用自定义标题栏仍使用原来的间距。

GTK 3's automatically generated titlebars had undersized buttons and
could clip the close button. The patch removes the compact button overrides
and resets the right button group's negative margin only under
`.default-decoration`. Application-defined headerbars keep their spacing.

### Patch2: [`03-maximized-restore-button.patch`](03-maximized-restore-button.patch)

GTK 3 在窗口最大化后仍保留 `.titlebutton.maximize` 类，而主题隐藏了 GTK 自带的符号图标，
导致按钮一直显示“最大化”。补丁在四份明暗样式表中根据窗口的 `.maximized` 状态，
为正常、失焦、悬停、按下四种状态选用已有的“还原”图片，并覆盖 1× 和 2× 资源。

GTK 3 keeps `.titlebutton.maximize` when the window is maximized. The theme
hides GTK's symbolic icon, so the patch uses the window's `.maximized` class
to select the existing 1× and 2× restore images for normal, backdrop, hover
and pressed states in all four GTK 3 stylesheets.

**上游已合并 / Merged upstream:** Patch1 和 Patch2 已作为两个独立提交合并到上游
master（`f393972`、`4efc31e`，见
[linuxdeepin/deepin-gtk-theme#169](https://github.com/linuxdeepin/deepin-gtk-theme/pull/169)）。
上游尚未发布新 tag，因此当前 25.3.7 源码包仍需要这两个补丁；下次更新 tag 后可移除。

Both GTK 3 fixes were merged as separate commits on upstream master
(`f393972`, `4efc31e`) in
[linuxdeepin/deepin-gtk-theme#169](https://github.com/linuxdeepin/deepin-gtk-theme/pull/169).
No newer release tag exists yet, so the package still applies both patches
to 25.3.7; drop them after the next upstream tag.

## Build notes

This is a data/theme package, not compiled code. The spec installs the GTK,
GNOME Shell and metacity themes.

## GTK 4 coverage (intentionally none)

GTK 3 使用 Deepin 主题，GTK 4 和 libadwaita 使用各自的原生样式。GTK 4 的窗口和菜单图标
由[图标主题的继承顺序](../deepin-icon-theme/README.md)处理。

Upstream ships **no `gtk-4.0` directory**; the package installs only
`gtk-2.0` and `gtk-3.0` CSS under `/usr/share/themes/deepin{,-dark}`.

This is deliberate for this Remix: GTK 4 output should stay stock
(GTK's built-in `Default` stylesheet for plain GTK 4, libadwaita's own
stylesheet for `Adw.*` applications).  Only GTK 3 should follow the deepin
look.

Two consequences worth knowing:

- `gtk-theme-name=deepin` has no effect on GTK 4.  So does setting it to
  `Adwaita` or `Default`: none of those names has a `gtk-4.0` directory, so
  GTK 4 lands on the same built-in sheet either way.
- Do **not** "fix" this by generating a `gtk-4.0/gtk.css` from the libadwaita
  gresource unless the goal changes to theming GTK 4.  A plain GTK 4 process
  cannot `@import` a libadwaita resource (the CSS must be vendored), and GTK
  4.24.2 does not evaluate `@media (prefers-color-scheme: dark)` inside a
  theme stylesheet, so the dark variant would have to be unwrapped into a
  `gtk-dark.css` selected by `color-scheme=prefer-dark`.

For GTK 4 window controls and menu icons, see the
[icon theme's Adwaita fallback](../deepin-icon-theme/README.md).
