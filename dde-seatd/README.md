# dde-seatd packaging notes

Upstream: https://github.com/linuxdeepin/dde-seatd  
Source used by this spec: direct linuxdeepin upstream (tag `0.9.3-3`, RPM version `0.9.3`)

Spec: `dde-seatd.spec`

## 补丁说明 / Patches

### Patch0: [`01-hold-group-vt-fd.patch`](01-hold-group-vt-fd.patch)

为每个分组虚拟终端（VT）保留打开的 `tty_fd`，在释放分组或销毁 seat 时恢复终端状态并关闭。
这样 logind 就不会把合成器的 VT 误判为空闲并启动 `kmsconvt`，
避免键盘模式被重置后按 `Alt+F4` 意外切换到 tty4。

seatd normally opens the grouped VT only while switching it and then closes
the fd. systemd-logind uses the VT's open count to decide whether the VT is
busy; with the fd closed it starts `autovt@ttyN`/`kmsconvt` on the compositor
VT. TTYReset then restores kernel keyboard mode and re-enables VT switching,
so Alt+F4 can escape to another VT. The patch keeps the fd open for the
lifetime of the grouped VT and closes it on seat/group destruction.

## Build notes

This is a runtime correctness fix for Fedora's logind/kmscon combination. It
does not change the seatd protocol.
