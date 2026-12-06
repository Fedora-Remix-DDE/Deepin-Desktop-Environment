# util-dfm packaging notes

Upstream: https://github.com/linuxdeepin/util-dfm  
Source used by this spec: direct linuxdeepin upstream (1.4.6)  
Spec: `util-dfm.spec`

## Patches

### `01-openssl4-sm3.patch`
OpenSSL 4 no longer exports the `EVP_sm3()` convenience helper. The patch uses
`EVP_get_digestbyname("SM3")`, which works on both OpenSSL 3 and 4. Without it
the optical-disc SM3 hash helper does not link on Fedora 45.

### `02-pc-remove-cmake-modules.patch`
The installed `dfm-search.pc` listed `Boostsystem` and `Threads` in `Requires`.
Those are CMake targets, not pkg-config modules, so `pkg-config --libs
dfm-search` failed for downstream builds. The patch removes them from the
public `Requires` line.

## Build notes

The package provides the DFM search/burn libraries and the `dfm6-search` CMake
package used by dde-grand-search.
