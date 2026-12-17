# deepin-pw-check packaging notes

Upstream: https://github.com/linuxdeepin/deepin-pw-check  
Source used by this spec: direct linuxdeepin upstream (6.1.0)  
Spec: `deepin-pw-check.spec`

## 补丁说明 / Patches

### Patch0: [`01-use-shipped-policy.patch`](01-use-shipped-policy.patch)

从 Makefile 的默认构建依赖中移除 `ts_to_policy`，直接安装随源码提供的 polkit 策略。
这样即使 Fedora 没有 `deepin-policy-ts-convert`，仍可构建密码校验库和 PAM 模块。

Fedora does not ship `deepin-policy-ts-convert`. The translated polkit
policy file is already present in `misc/polkit-action`, so the patch removes
`ts_to_policy` from the Makefile's build dependencies while keeping the
password library and PAM module in the build.

### Patch1: [`02-Mangle-Suit-Cracklib2.9.6.patch`](02-Mangle-Suit-Cracklib2.9.6.patch)

为 `word_check.c` 和技术文档示例中的 `Mangle()` 调用增加 `char area[STRINGSIZE]`
缓冲区作为第三个参数，适配 Cracklib 2.9.6 的接口，修复参数不足导致的编译失败。

Cracklib 2.9.6 changed the private `Mangle()` helper to take a caller-provided
buffer. The patch updates `word_check.c` and the documentation example to the
new signature. Without it the PAM module does not compile against Fedora's
cracklib.

## Build notes

The spec also moves the upstream `/usr/lib` shared library into `%{_libdir}`,
which is `/usr/lib64` on both Fedora x86_64 and aarch64.
