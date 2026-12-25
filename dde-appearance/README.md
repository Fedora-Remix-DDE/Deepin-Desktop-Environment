# dde-appearance packaging notes

- Upstream: https://github.com/linuxdeepin/dde-appearance
- Source used by this spec: direct linuxdeepin upstream (6.3.2)
- Spec: `dde-appearance.spec`

## 补丁说明 / Patches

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

上游 6.3.2 的 `494280d fix(appearance): sync GTK appearance settings` 已经实现了
GSettings 与 GTK 3/4 `settings.ini` 同步（覆盖主题、图标、字体、cursor、按钮布局、
自动主题切换和缺失文件创建），原来的 `01-gtk-wayland-settings.patch` 已由上游吸收并删除。
本地仅保留 `02-normalize-fonts.patch` 做字体族规范化。

Upstream 6.3.2 (`494280d`) now synchronizes GSettings and GTK 3/4 `settings.ini`
itself, so the former `01-gtk-wayland-settings.patch` was dropped. Only
`02-normalize-fonts.patch` remains for resolving unavailable font families at startup.
See also the [control center's font settings](../dde-control-center/README.md).
