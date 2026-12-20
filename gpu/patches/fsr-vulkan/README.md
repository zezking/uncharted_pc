# Local changes to gpu/third_party/fsr-vulkan

The submodule points at FireBurn/FSR-Vulkan `3838710` (the last commit before the
v2.0.0 `usvk_*` rewrite, which drops the `ffx-vk_*` headers and `ffx-vulkan::*`
targets the game links). `build.sh` applies the patches here to its working tree
when they are not applied yet:

- `0001-...`: `BB_FSR4_PROFILE` (GPU time per FSR 4 pass) and `BB_FSR4_STATS` (driver
  statistics of each pass) in the FSR 4 provider, rebased onto the multi-variant
  provider (v07/4.1.2/4.1.2-lite) and labelled per variant pass roles.
- `0002-...`: `#include <mutex>` in the FFX Vulkan backend; libc++ (the Windows MSYS2 CLANG64
  build) does not include it transitively, and upstream's new portability-header fix
  only covers non-Windows builds.

Dropped upstream (no longer patched):
- FSR 3.1 frame generation frame tagging/retire (was 0003) is fixed in 3838710.
