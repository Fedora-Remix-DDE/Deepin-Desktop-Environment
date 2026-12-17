# dde-appearance packaging notes

- Upstream: https://github.com/linuxdeepin/dde-appearance
- Source used by this spec: direct linuxdeepin upstream (6.3.1)
- Spec: `dde-appearance.spec`

## 补丁说明 / Patches

### Patch0: [`01-gtk-wayland-settings.patch`](01-gtk-wayland-settings.patch)

原生 Wayland 应用读不到 X11 的 XSETTINGS，导致控制中心已切换外观，GTK 应用仍用旧设置。
在 Treeland 下，服务启动和外观变化时用 `QGSettings` 的驼峰键名同步主题、图标、字体、
光标、明暗偏好和窗口按钮布局。补丁也为新账户创建 GTK 3/4 的 `settings.ini`，
以 UTF-8 写入主题、图标、字体和按钮布局，保留已有的自定义布局。

Native Wayland clients cannot read X11's XSETTINGS. On Treeland, startup
and appearance changes now update the theme, icons, font, cursor, color
preference and button layout using the camelCase keys that `QGSettings`
expects. The patch also creates missing GTK 3/4 `settings.ini` files and
writes the theme, icons, font and button layout in UTF-8. Custom button
layouts take precedence over the fallback for close-only layouts.

### Patch1: [`02-normalize-fonts.patch`](02-normalize-fonts.patch)

旧配置中的 `Source Han Sans SC`、`Noto Mono` 等字体名在 Fedora 上可能没有精确匹配，
导致字体和字号都无法更新。服务启动时保留有效字体名，用 fontconfig 解析别名；
仍无法匹配时从对应的标准或等宽字体列表中选取首项，再把规范名称写回 DConfig。
若任一列表为空则跳过，避免写入无效值。

An unavailable family such as `Source Han Sans SC` or `Noto Mono` could
block both font and size changes. At startup the service keeps valid names,
resolves aliases through fontconfig and falls back to the first family in
the corresponding standard or monospace list. It saves corrected names to
DConfig and skips normalization if either list is empty.

## Build notes

`utils::isTreeland()` guards the new GTK synchronization path. Font
normalization runs at service startup. See also the
[control center's font settings](../dde-control-center/README.md).
