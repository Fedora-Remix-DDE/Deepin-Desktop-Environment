# deepin-system-monitor packaging notes

Upstream: https://github.com/linuxdeepin/deepin-system-monitor  
Source used by this spec: direct linuxdeepin upstream (6.5.53)  
Spec: `deepin-system-monitor.spec`

## 补丁说明 / Patches

### Patch0: [`01-skip-ts-convert.patch`](01-skip-ts-convert.patch)

主程序直接安装随源码提供的 `.desktop` 文件和 polkit 策略，系统服务也复用已有策略。
移除 CMake 中重新生成这些文件的目标，避免缺少 `deepin-policy-ts-convert`
和 `deepin-desktop-ts-convert` 时配置失败。

Fedora does not ship `deepin-policy-ts-convert` or
`deepin-desktop-ts-convert`. The patch drops the CMake regeneration
targets and uses the shipped desktop entry and polkit policies for the
application and system server.

### Patch1: [`02-security-memory-safety.patch`](02-security-memory-safety.patch)

Backport of the five commits in
[Fedora-Remix-DDE/deepin-system-monitor#829](https://github.com/linuxdeepin/deepin-system-monitor/pull/829):

- `netif`: use the kernel UAPI `struct ethtool_cmd` from
  `<linux/ethtool.h>` instead of the 32-byte hand-written copy that
  caused a 12-byte stack overwrite and the stack-smashing crash/restart
  loop;
- `wm`: validate X11 property format/length before casting, bound
  `_NET_WM_ICON` pixel blocks, cap atom enumeration, and guard
  window-tree cache lookups;
- `gui`: validate `flatpak info` `Location:` output before indexing;
- `process`: validate `/proc/<pid>/stat` delimiters and cap
  `/proc/<pid>/environ` at 64 KiB in both main and popup copies;
- `system-server`: validate DKapture callback payload sizes, run polkit
  authorization before root `systemctl`, reject option-like service
  names and require exact unit matching.

The patch is generated against the 6.5.53 tarball and applies after
Patch0. The spec also builds with `-DENABLE_DKAPTURE=OFF` because
`libdkapture.so` is not packaged on Fedora, and clears the unused root
capabilities from the system-server unit. The Clang `-O3` ThinLTO and
`ld.lld` build flags remain unchanged.

## Build notes

**上游已修复 / Fixed upstream:** 6.5.53 的 V3 插件仅提供卡片，不再创建多余的托盘占位项，
因此已移除 `02-system-monitor-tray-carrier.patch`。

The former `02-system-monitor-tray-carrier.patch` is no longer needed:
upstream 6.5.53 makes the V3 plugin a pure-card plugin (`Attribute_HasCard`
only), so there is no tray carrier item to rename or hide.

The main RPM installs the system server and its unit. The SELinux policy
comes from the separate `deepin-system-monitor-selinux` package.
