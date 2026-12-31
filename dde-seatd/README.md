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

### Patch1: [`02-wait-for-client-exit-before-vt-restore.patch`](02-wait-for-client-exit-before-vt-restore.patch)

在 libseat client 进程真正退出后，再对其 VT 调用 `vt_close_fd()`/`vt_close()` 恢复
`KD_TEXT`。关机时 `treeland.service` 被 SIGTERM 关闭，libseat socket 可能先于
compositor 进程退出完成而断开；如果此时立刻做 `KDSETMODE(KD_TEXT)`，fbcon 会触发
`fbdev` 强制 modeset，并与 compositor 仍在进行的 DRM master/fd teardown 竞态。
补丁通过 pidfd 等待 client 进程退出后再清理 VT；超时则跳过 VT 恢复，避免和仍然存活
的 compositor 抢显示。这样既保留关机时把活动 VT 交还文本控制台、显示 systemd
关机信息的行为，也消除关机卡死的竞态窗口。

Wait for the libseat client process to exit before restoring its VT to
`KD_TEXT`. On shutdown, `treeland.service` is terminated by SIGTERM and the
libseat socket can disconnect before the compositor process has finished
exiting. Restoring `KD_TEXT` at that point makes fbcon perform a forced
fbdev modeset concurrently with the compositor's DRM master/fd teardown.
The patch waits for the client process to exit via pidfd before cleaning up
the VT, and skips the VT restore on timeout instead of racing a live
compositor. The active VT is still handed back to the text console for
systemd shutdown messages, without the shutdown race window.

## Build notes

This is a runtime correctness fix for Fedora's logind/kmscon combination. It
does not change the seatd protocol.
