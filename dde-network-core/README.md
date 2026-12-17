# dde-network-core packaging notes

- Upstream: https://github.com/linuxdeepin/dde-network-core
- Source used by this spec: direct linuxdeepin upstream (6.3.1)
- Spec: `dde-network-core.spec`

## 补丁说明 / Patches

### Patch0: [`01-skip-dss-plugin.patch`](01-skip-dss-plugin.patch)

为依赖 `dde-session-shell` 的锁屏网络插件增加 `BUILD_DSS_PLUGIN` 开关，默认开启。
Fedora 使用 DDM/Treeland，spec 传入 `OFF`，避免缺少 DSS 依赖时构建失败。
控制中心和任务栏网络插件仍正常构建。

The DSS (lock screen) network plugin is only useful with `dde-session-shell`,
which Fedora does not build. The patch makes the subdirectory optional
(`BUILD_DSS_PLUGIN`, default ON for upstream) and the spec passes `OFF`, so
the build can keep the control center and dock plugins without that dependency.

## Build notes

**上游已修复 / Fixed upstream:** 6.3.0 已包含标准 NetworkManager 兼容逻辑，
Fedora 只需设置 `-DENABLE_DEEPIN_NMQT=OFF`，不再应用 `02-nm-api-compat.patch`。

Upstream 6.3.0 merged the stock-NetworkManager compatibility work: the
`ENABLE_DEEPIN_NMQT` build switch and the `addAndActivateConnection2Compat` /
`compatReapplyFlags` helpers are now in the upstream tree, so the old
`02-nm-api-compat.patch` is gone.  The Fedora spec still passes
`-DENABLE_DEEPIN_NMQT=OFF` and keeps the optional DSS plugin disabled.
The dock network plugin and the secret dialog are installed normally.
