# deepin-gtk-theme packaging notes

Upstream: https://github.com/linuxdeepin/deepin-gtk-theme  
Source used by this spec: direct linuxdeepin upstream (26.12.30)  
Spec: `deepin-gtk-theme.spec`

## 补丁说明 / Patches

### Patch0: [`01-fsf-address.patch`](01-fsf-address.patch)

将明暗两套 GNOME Shell CSS 许可证注释中的旧 FSF 邮寄地址换为 GNU 许可证网址，
消除 rpmlint 的过期地址提示。仅修改注释，许可证条款和主题样式不变。

Both GNOME Shell stylesheets now point to the GNU licenses URL instead
of the old FSF postal address. This clears the rpmlint warning without
changing the license terms or the rendered theme.

### 已并入上游 / Merged upstream

- `02-headerbar-default-decoration.patch` 和 `03-maximized-restore-button.patch`
  对应上游 PR [linuxdeepin/deepin-gtk-theme#169](https://github.com/linuxdeepin/deepin-gtk-theme/pull/169)
  （`f393972`、`4efc31e`），已包含在 26.12.30 标签中，补丁文件已删除。

The former `02-headerbar-default-decoration.patch` and
`03-maximized-restore-button.patch` correspond to the two commits merged in
[linuxdeepin/deepin-gtk-theme#169](https://github.com/linuxdeepin/deepin-gtk-theme/pull/169)
and are included in the 26.12.30 tag; the patch files were removed.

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
