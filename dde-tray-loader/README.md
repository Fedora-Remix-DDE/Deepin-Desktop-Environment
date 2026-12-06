# dde-tray-loader packaging notes

Upstream: https://github.com/linuxdeepin/dde-tray-loader  
Source used by this spec: direct linuxdeepin upstream (6.2.2)  
Spec: `dde-tray-loader.spec`

## Patches

### `01-applet-window-translucency.patch`
Some tray plugins return an applet widget that is still a child of the
plugin's item widget. The old loader reparented it and then set
`WA_TranslucentBackground`/`winId()`, so Qt had already selected an opaque
surface format. The patch adds `WidgetPlugin::prepareAppletWindow()`, which
sets the attribute before reparenting and before creating the native window.
This fixes black/opaque popup backgrounds on Qt 6.11.

## Build notes

The patch is shared by all tray plugins; it does not change plugin APIs.
