# dde-tray-loader packaging notes

- Upstream: https://github.com/linuxdeepin/dde-tray-loader
- Source used by this spec: direct linuxdeepin upstream (6.3.1)
- Spec: `dde-tray-loader.spec`

## 补丁说明 / Patches

### Patch0: [`01-applet-window-translucency.patch`](01-applet-window-translucency.patch)

蓝牙等托盘插件可能返回仍有父控件的弹窗。补丁让两条显示路径共用
`prepareAppletWindow()`，在 `setParent()` 或 `winId()` 创建原生窗口前设置
`WA_TranslucentBackground`，使 Qt 选择带透明通道的格式，修复弹窗黑底或不透明的问题。

Some tray plugins return an applet widget that is still a child of the
plugin's item widget. Both popup paths now use `prepareAppletWindow()`
to set `WA_TranslucentBackground` before `setParent()` or `winId()` can
create a native window. Qt can then select an ARGB surface instead of
giving the applet a black, opaque background.

## Build notes

The patch is shared by all tray plugins; it does not change plugin APIs.
