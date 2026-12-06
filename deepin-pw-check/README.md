# deepin-pw-check packaging notes

Upstream: https://github.com/linuxdeepin/deepin-pw-check  
Source used by this spec: direct linuxdeepin upstream (6.0.13)  
Spec: `deepin-pw-check.spec`

## Patches

### `01-use-shipped-policy.patch`
Fedora does not ship `deepin-policy-ts-convert`. The translated PAM/polkit
policy file is already present in `misc/polkit-action`, so the patch removes
`ts_to_policy` from the Makefile build target. This is a build-only Fedora
adaptation.

### `02-Mangle-Suit-Cracklib2.9.6.patch`
Cracklib 2.9.6 changed the private `Mangle()` helper to take a caller-provided
buffer. The patch updates `word_check.c` and the documentation example to the
new signature. Without it the PAM module does not compile against Fedora's
cracklib.

## Build notes

The spec also moves the upstream `/usr/lib` shared library into `%{_libdir}`,
which is `/usr/lib64` on both Fedora x86_64 and aarch64.
