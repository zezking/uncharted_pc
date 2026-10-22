# DLSS 5 Neural Rendering on this port — findings and integration plan

Branch: `experimental/dlss5-nr` (off `linux`). Status 2026-10-22: **blocked on NVIDIA's model
library, not on the port.** The renderer side can be wired; the Linux `libnvidia-ngx-dlssnr.so`
does not exist in any public package yet, and no public header documents feature 18.

This branch contains the evidence and the probe, so the question can be re-answered in one command
after a driver update, a new SDK, or a Linux build of a DLSS 5 title appears.

## What DLSS 5 is

DLSS 5 is not a newer Super Resolution model. It is **Neural Rendering** (NGX feature 18): a final
rendering stage that takes the engine's frame — colour, motion vectors, and engine data such as
albedo, lighting and normals — and synthesises photoreal lighting and materials on top of it. One
frame in, one frame out; deterministic and temporally stable by design. It is integrated per game
through Streamline with model choice and per-object/ per-pixel artistic controls.

Consequences for this port:

- It cannot replace `DLSS/FSR` as an upscaler: it does not reconstruct resolution, it re-shades an
  already reconstructed frame. Performance still comes from DLSS 4.x SR / FSR / frame generation.
- It needs 3D guidance. A translated PS4 renderer must expose albedo/normals/lighting to get the
  3D-guided result; colour + optical-flow motion vectors alone is the "AI filter" approximation used
  by the modding tools, not the real thing.
- At launch it is RTX 50 only (RTX 40 was announced later); the model is large and expensive.

## What this machine reports

RTX 5070 Ti, driver 615.78.08, DLSS SDK 310.9.1 (`~/.local/opt/dlss-sdk`).

The driver's NGX core knows the feature — it is in `libnvidia-ngx.so.615.78.08`:

```text
DLSSNR
DLSSNR.Available
DLSSNR.FeatureInitResult
DLSSNR.MinDriverVersionMajor
DLSSNR.MinDriverVersionMinor
DLSSNR.NeedsUpdatedDriver
```

`out/dlss5_probe` (this branch) creates a real Vulkan device and asks NGX directly:

```text
feature 1 instance extension requirements: 0x00000001
    VK_KHR_get_physical_device_properties2 (v2)
feature 18 instance extension requirements: 0x00000001
    VK_KHR_get_physical_device_properties2 (v2)
  feature 1 device extensions: 0x00000001
    VK_NVX_binary_import (v1)
    VK_NVX_image_view_handle (v2)
    VK_KHR_buffer_device_address (v1)
    VK_KHR_push_descriptor (v2)
  feature 18 device extensions: 0x00000001
    VK_NVX_binary_import (v1)
    VK_NVX_image_view_handle (v2)
    VK_KHR_buffer_device_address (v1)
    VK_KHR_push_descriptor (v2)

  SuperSampling.Available                  = 1
  DLSSNR.Available                         = 0
  DLSSNR.NeedsUpdatedDriver                = 0
  DLSSNR.MinDriverVersionMajor             = 0
  DLSSNR.MinDriverVersionMinor             = 0
  DLSSNR.FeatureInitResult                 = 0xBAD00004 (FAIL_FeatureNotFound)

  creating feature 1 (super sampling)   CreateFeature1  0x00000001 Success
  creating feature 18 (neural rendering) CreateFeature1  0xBAD0000B FAIL_UnableToInitializeFeature
```

Feature 1 is the control: it succeeds on the same code path with `libnvidia-ngx-dlss.so.310.9.1`
in the search path, so the plumbing, the project id and the device extensions are right. Feature 18
fails for exactly one reason, printed in `out/dlss5-probe-data/nvngx.log`:

```text
[NGXLoadFromPath] Loading most recent 'libnvidia-ngx-dlssnr.so' snippet from '<dir>'...
[NGXSecureLoadFeature] warning: ModuleName - libnvidia-ngx-dlssnr.so doesn't exist in any of the
search paths!
```

Roughly what happens when the feature is enabled:

```text
dlssnr_vk_init / dlssnr_vk_create  (OptiScaler's Windows forwarder)  ->  nvngx_dlssnr.dll
```

## Why it is blocked

1. **No Linux model module.** The public DLSS SDK ships `libnvidia-ngx-dlss`, `-dlssd`, `-dlssg`
   only. `nvngx_dlssnr.dll` (310.8.x, ~158 MB) exists in Windows builds of DLSS 5 titles and is not
   loadable by the Linux NGX core. A Linux build of a DLSS 5 title, or an NVIDIA developer SDK with
   the NR model, is required.
2. **No public ABI.** The public headers stop at feature 13 (`RayReconstruction`); feature 18 is
   `Reserved18`. The Vulkan parameter contract (which tags the model wants, their formats and
   layouts) is undocumented. The modding ecosystem reverse-engineered enough of it for D3D12 and,
   through a custom forwarder, for Vulkan — nothing of that is in a form this port can rely on.
3. **The NGX update service has no `dlssnr` package either.** The driver's `nvidia-ngx-updater`
   fails before it names a feature (`Failed to download file nvngx_server_config`), so the public
   bucket was enumerated directly instead. `https://ngx.download.nvidia.com/` is
   `ngx-ota-nvidia-com`, a public S3 listing. Its two tenants
   (`257a0e72-...`, `d6e9b45e-...`) serve feature sets `dlss`, `dlssd`, `dlssg`, `dlss_override`,
   `dlisp`, `sl_sdk_0`, `nvbcast`, `rise`, ... — and **no `dlssnr` directory and no NR entry in
   either `nvngx_server_config.txt`** (the listing is capped at 1000 keys, but the configs are
   authoritative and name every feature the service distributes). The bucket also hosts the
   `nvngx_mapping.json` / `nvngx_deny_list.txt` files; the Linux mapping is `[]`.
4. **The public SDK does not carry it either.** The newest release (310.9.16, 2026-10-16) ships
   `libnvidia-ngx-dlss`, `-dlssd` and `-dlssg` for Linux; no `-dlssnr`.

## Implemented in the port

The port-side work is done; only NVIDIA's model is missing. Two routes are wired:

| Path | State |
| --- | --- |
| `gpu/dlss_bridge` ABI 3 | `NrAvailable`, `NrCreate`, `NrEvaluate`, `NrRelease`. Queries `DLSSNR.Available`, merges feature 18's device extensions, creates it with `NVSDK_NGX_VULKAN_CreateFeature1(..., 18, ...)` and evaluates with the colour/depth/motion/output contract it shares with Super Resolution. |
| `vk_dlss.cpp` / `.h` | `NrAvailable`, `NrDesc`, `CreateNr`, `EvaluateNr`, `ReleaseNr`, guarded by `api->abi >= 3`. |
| `vk_temporal_upscaler.cpp` | `BB_DLSS_NR=1`: `RecordNr` runs after the upscaler (and RCAS) into a separate `nr_image`, and the blit to the UI image reads the NR result; any failure logs once and falls back to the plain upscaled frame. |
| `tools/dlss5/install-layer.sh` | Pins and installs DLSS5VKLayer 0.3.1-2 (AGPL) into `out/dlss5-layer`, SHA256-checked. Not vendored, not redistributed. |
| `tools/dlss5/model-status.sh` | Says whether a model exists, in native or Windows form, including installed games. |
| `run.sh` | `BB_DLSS_NR=layer` starts the Wine helper and exports `VKLayer_DLSS5=1` / `XDG_DATA_DIRS` when the layer and `nvngx_dlssnr.dll` are present. |
| `tools/dlss5_probe.cpp`, `tools/dlss_bridge_smoke.cpp` | Evidence tools; the smoke test also prints `DLSSNR.Available`. |

### What was verified

```text
$ ./out/dlss-bridge-smoke
  DLSS 5 Neural Rendering unavailable (0xbad00004; the NGX model is not installed)
  NGX initialised, frame generation max count: 0
  DLSS 1280x720 -> 1920x1080, quality 1, preset 0
PASS: DLSS feature 1280x720 -> 1920x1080

$ BB_UPSCALER=dlss BB_DLSS_NR=1 ./uncharted.sh u1     # 45 s, watchdog ends it
DLSS: DLSS 5 Neural Rendering unavailable (0xbad00004; the NGX model is not installed)
DLSS: ready
DLSS 5 Neural Rendering: BB_DLSS_NR is set but NVIDIA's dlssnr model is not installed
# the game renders normally and the upscaler keeps working

$ VKLayer_DLSS5=1 BB_DLSS_NR=layer ./uncharted.sh u1  # layer installed, no DLL yet
[dlssnr-layer] === VK_LAYER_NV_dlssnr loaded (VKLayer_DLSS5=1) ===
[dlssnr-layer] [layer] vkCreateDevice -> ... on NVIDIA GeForce RTX 5070 Ti (inert=0 enabled=1)
[dlssnr-layer] [layer] swapchain ... 1920x1080 hdr=0 passThrough=0
[dlssnr-layer] [comp] building 1920x1080, model 1920x1080, display-referred
```

The last one is the important compatibility result: the layer attaches to this port's Vulkan
device and composes its pass, and with no model it passes the frame through.

## What the native pass needs to become active

1. `libnvidia-ngx-dlssnr.so.310.x` in `<user>/dlss/` (or beside `bb-probe`). The bridge searches
   with NGX, so no port change is needed. `./out/dlss5_probe` then reports
   `DLSSNR.Available = 1` and a successful `CreateFeature1(18)`.
2. `BB_DLSS_NR=1` in the launch environment. The pass runs on the HUD-less upscaled frame; the UI
   is composed afterwards, so the model never re-shades the interface.

What is still approximate natively: the model gets colour, depth and the camera/object motion
vectors, but no albedo/normals/lighting tags. The renderer detects G-buffer draws (`gbuffer_draw`)
and captures by shader hash; tagging those MRTs is the next quality step once the model exists.
The Windows layer route uses swapchain colour and synthetic optical-flow vectors, so it is the
same approximation with the additional cost of reading the finished frame.

## Running the probe

```bash
DLSS_SDK_ROOT=~/.local/opt/dlss-sdk bash build.sh     # builds out/dlss5_probe too

# optional arguments add model search directories; pass one that holds a libnvidia-ngx-dlss.so.*
# to exercise the Super Resolution control path
./out/dlss5_probe out/ ~/bbport/out
```

Read the last block: `SuperSampling.Available`, `DLSSNR.*`, and the two `CreateFeature1` results.
`DLSSNR.Available = 1` plus a successful feature 18 creation means a model module is installed and
the wiring below becomes testable.

## How to unblock

The model ships with DLSS 5 games; there is no public standalone download:

- **Where Winds Meet** (installed here, free): NVIDIA showed DLSS 5 running in it; the game's own
  news says early access arrives **at the end of November 2026**. The runtime will be in
  `Engine/Binaries/Win64r/Streamline/` as `nvngx_dlssnr.dll` (and Streamline's `sl.dlss_nr.dll`).
- **NBA 2K27** ships it now.
- A native Linux `libnvidia-ngx-dlssnr.so` would come with a native DLSS 5 Linux title; none exists
  yet.

Once a copy exists:

```bash
tools/dlss5/model-status.sh                     # where the model is (or what is missing)
# native module:
cp libnvidia-ngx-dlssnr.so.310.x user/dlss/ && BB_DLSS_NR=1 ./uncharted.sh u1
# Windows DLL through the layer:
tools/dlss5/install-layer.sh
dlssnr-helper import-binaries /path/with/nvngx_dlssnr.dll
BB_DLSS_NR=layer ./uncharted.sh u1
```

## References

- NVIDIA, *DLSS 5: 3D-Guided Neural Rendering* and the DLSS 5 FAQ (feature, inputs, controls).
- `NVIDIA/DLSS` — public SDK, feature enum (13 = RR, 18 reserved), Linux libraries.
- `y4my4my4m/OptiScaler_DLSSNR_Multipass_MFG` (`OptiScaler/dlssnr/`) — study reference for the
  Windows/Vulkan driving of the NR model; no code is taken from it.
- `bmitch87/DLSS5VKLayer` — the post-process layer route on Linux, with its own caveats.
- `/usr/share/doc/nvidia/html/ngx.html` — NGX core/updater configuration on Linux.
