# util-dfm packaging notes

Upstream: https://github.com/linuxdeepin/util-dfm  
Source used by this spec: direct linuxdeepin upstream (1.4.7)  
Spec: `util-dfm.spec`

## 补丁说明 / Patches

### Patch0: [`01-openssl4-sm3.patch`](01-openssl4-sm3.patch)

光盘刻录模块改用 `EVP_get_digestbyname("SM3")` 按名称查找 SM3 算法，
避免链接 OpenSSL 4 已不再导出的 `EVP_sm3()` 符号，同时兼容 OpenSSL 3。

OpenSSL 4 no longer exports the `EVP_sm3()` convenience helper. The patch uses
`EVP_get_digestbyname("SM3")`, which works on both OpenSSL 3 and 4. Without it
the optical-disc SM3 hash helper does not link on Fedora 45.

### Patch1: [`02-pc-remove-cmake-modules.patch`](02-pc-remove-cmake-modules.patch)

从 `dfm-search.pc.in` 的 `Requires` 删除 `Boostsystem` 和 `Threads`。
这两个 CMake 依赖名没有对应的 `.pc` 文件，原先会让生成的 `dfm6-search.pc`
引入无法解析的依赖，影响开发包安装和下游构建。

The `dfm-search.pc.in` template now omits `Boostsystem` and `Threads`
from `Requires`. Those CMake dependency names have no matching pkg-config
modules. Removing them prevents unresolved RPM dependencies and lets
downstream builds query `pkg-config --libs dfm6-search`.

## Build notes

The package provides the DFM search/burn libraries and the `dfm6-search` CMake
package used by dde-grand-search.

## 1.4.7 dependency note

dde-file-manager 6.7.0's smart-directory plugin requires the dfm-search
APIs added in util-dfm 1.4.7 (`SearchEntryKind`, `setEntryKind`,
`setSearchScope`, and `setTimeRangeFilters`).  Build util-dfm 1.4.7 before
dde-file-manager 6.7.0.
