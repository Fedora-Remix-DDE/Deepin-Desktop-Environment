# dde-control-center packaging notes

- Upstream: https://github.com/linuxdeepin/dde-control-center
- Source used by this spec: direct linuxdeepin upstream (6.3.3)
- Spec: `dde-control-center.spec`

## 补丁说明 / Patches

### Patch0: [`01-fedora-branding.patch`](01-fedora-branding.patch)

系统信息页识别 `DSysInfo::Fedora` 后，显示 Fedora 产品名、系统版本和 Fedora Remix DDE
标志。QML 在缺少标志路径时使用随包安装的 SVG，避免出现空白标志或误显示 UOS。

The system information page now recognizes `DSysInfo::Fedora`, displays
the Fedora version from `DSysInfo::productVersion()` and identifies the
spin as Fedora Remix DDE. QML falls back to the packaged SVG instead of
showing a blank logo or UOS branding.

### Patch1: [`02-skip-ts-convert.patch`](02-skip-ts-convert.patch)

移除 CMake 配置时对 `translate_ts2desktop.sh` 的调用，直接安装源码中已翻译的
`.desktop` 文件，避免因 Fedora 缺少 `deepin-desktop-ts-convert` 而中止构建。

CMake now installs the translated `.desktop` file from the source tree
without running `translate_ts2desktop.sh`. This avoids a configuration
failure on Fedora, which lacks `deepin-desktop-ts-convert`.

### Patch2: [`03-treeland-font-state.patch`](03-treeland-font-state.patch)

在 Treeland 下从 DTK 的 `DPlatformTheme` 读取并跟踪标准字体、等宽字体和字号。
字体下拉框只响应用户选择，字号滑块跳过初始化和无效索引，避免打开页面就把配置改成首项。
上游 6.3.2 已通过 `roundedRate()` 统一刷新率精度，因此补丁中原先修改
`dccscreen.cpp` 的显示刷新率 hunk 已删除。

On Treeland, the page reads and tracks both font families and the point
size through DTK's `DPlatformTheme`. The selectors write only on user
activation, and the size slider ignores initialization and invalid indices.
Opening the page no longer overwrites the setting with the first item.
Upstream 6.3.2 now normalizes refresh-rate precision with `roundedRate()`, so
the former `dccscreen.cpp` display hunk was removed from this patch.

## Build notes

The spec builds the control center against Fedora's Qt 6, DTK 6,
`deepin-pw-check-devel` and `dareader-devel`. The accounts/authentication
plugins are part of the normal Fedora build.

6.3.0 adds a separate settings data service.  The package now also installs
`dde-control-center-settings` (wrapper in `/usr/bin`, binary in
`/usr/libexec/deepin`), the `org.deepin.dde.ControlCenter.Settings1` D-Bus
service and `org.deepin.dde.control-center-settings.service`.  The new
service uses `Qt6::Qml`; the existing `cmake(Qt6Qml)` and
`cmake(Qt6QmlModelsPrivate)` build requirements already provide it.

6.3.1 adds the security-question password reset helper.  The spec packages
`/usr/bin/dde-security-question-helper` and builds it with Fedora's
`pkgconfig(libcrypt)` in addition to `deepin-pw-check-devel`.

6.3.2 installs the shared `libdisplay-wayland-client.so` library used by the
display and dock plugins to share one Wayland output-manager binding; it is
packaged in the main `dde-control-center` package.

6.3.3 stabilizes Treeland display mode switching and layout (including
deferred UI updates during transitions and stale Monitor cleanup), adds AVI
video wallpaper previews, and refreshes the Deepin ID sync warning tooltips.
All three local patches still apply.
