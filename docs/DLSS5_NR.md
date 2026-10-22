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
3. **The sanctioned model channel fails here.** The driver ships `nvidia-ngx-updater`, which
   downloads models into `ngx_models_path`. Enabled through `~/.config/nvidia-ngx-conf.json`
   (`allow_ngx_updater: true`), it creates the models directory and then fails to fetch NVIDIA's
   server config (`curl status=22`, 0-byte `Linux_amd64_nvngx_server_config.txt`). With
   `__NGX_LOG_LEVEL=3` its own log (`user/dlss-models/models/nvngx_update.log`) shows the failure
   before any feature is named:

   ```text
   [processSystemInfo] found gpu arch 0x1b0 driver r615.78
   [downloadFile] curl failed: HTTP response code said error
   [DownloadAppIndependentFiles] error: Failed to download file nvngx_server_config
   ```

   So even the app-independent path never reaches a feature list; the updater is not a way to get
   the model on this system today. NGX itself did learn the path: it searches
   `user/dlss-models/models/dlss/versions/0/files` for feature modules.
4. **The public SDK does not carry it either.** The newest release (310.9.16, 2026-10-16) ships
   `libnvidia-ngx-dlss`, `-dlssd` and `-dlssg` for Linux; no `-dlssnr`.

## What is in this branch

| Path | What it does |
|---|---|
| `tools/dlss5_probe.cpp` | Standalone probe: NGX init, feature 18 capability query, device extension requirements, control `CreateFeature1(1)`, `CreateFeature1(18)`. Run it and read the verdict. |
| `tools/dlss_bridge_smoke.cpp` | Exercises the port's own bridge path (load `libbbport_dlss.so`, configure, create the device, initialise NGX, create a DLSS feature). |
| `build.sh` | Builds `out/dlss5_probe`, the bridge and the smoke test when `DLSS_SDK_ROOT` points at a DLSS SDK checkout. |
| `docs/DLSS5_NR.md` | This file: evidence, blockers, integration plan. |

## Prerequisite that landed with this branch: DLSS SR on Linux

The Uncharted fork was still on the Windows-only bridge while Bloodborne already loaded
`libnvidia-ngx-dlss.so.<version>` on Linux. That is fixed here: `gpu/shadps4/.../vk_dlss.cpp`
loads `libbbport_dlss.so` / `bbport_dlss.dll` from beside `bb-probe` or `<user>/dlss`, finds
NVIDIA's library in the same places, and NGX initialises and creates features on Linux. Verified
on the RTX 5070 Ti: the smoke test creates a 1280x720 -> 1920x1080 feature, and a 60-second game
run (`BB_UPSCALER=dlss`) creates the 1920x1080 DLAA feature and never falls back to FSR.

DLSS Frame Generation remains Windows-only: the Linux SDK has no `nvngx_dlssg`.

The NR model would sit next to these as `libnvidia-ngx-dlssnr.so.<version>`; the rest of this
document is what changes once it exists.

The probe is guarded with `__has_include(<nvsdk_ngx.h>)`, so editors and CI without the SDK see a
clean file and a one-line build instruction instead of a cascade of unknown types.

## Integration plan (when a model module exists)

This is the shape the port needs; it is deliberately not implemented as dead code.

1. **Module and search path.** `libbbport_dlss.so` (or a second `libbbport_dlssnr.so`) loads
   `libnvidia-ngx-dlssnr.so.*` from `<exe dir>`, `<user>/dlss/` and `BB_DLSS_NR_PATH`, in that
   order — the same convention the Bloodborne Linux DLSS bridge uses for `libnvidia-ngx-dlss.so.*`.
   The port still ships no NVIDIA code.
2. **Device creation.** NGX needs `VK_NVX_binary_import`, `VK_NVX_image_view_handle`,
   `VK_KHR_buffer_device_address` and `VK_KHR_push_descriptor` at `vkCreateDevice`, plus
   `VK_KHR_get_physical_device_properties2` on the instance. A Vulkan layer cannot add these after
   the fact — this is why the port has to own the path, not a post-process layer.
3. **Inputs available today.** HDR scene colour after the temporal upscaler, depth, and the
   camera/object motion vectors (`camera_motion.comp`) are already produced for FSR/DLSS-FG. The
   HUD-less picture and the UI composition also exist for frame generation, so the neural stage can
   run on the HUD-less frame and keep the UI outside it.
4. **What is missing for real 3D guidance.** Albedo, normals and lighting. The renderer detects
   G-buffer draws (`gbuffer_draw`: MRT count >= 5 plus depth) and captures by shader hash, but the
   channel semantics are not tagged. Dumping those MRTs (`BB_FRAME_DUMP_TRIGGER`, `tools/drive.py`)
   is the next research step; only after that can the NR parameter block be filled the way the
   model expects.
5. **Call site.** After the temporal upscaler writes the scene colour and before the UI pass, the
   same place frame generation takes its inputs. Feature lifetime follows the upscaler's
   `CreateFeature`/`ReleaseFeature` pattern in `vk_dlss.cpp`; reset on resolution or provider change.
6. **Settings.** `BB_DLSS_NR=1`, `BB_DLSS_NR_PATH=<dir>`, launcher entry disabled while
   `DLSSNR.Available == 0`. Never enabled implicitly: without a model it is a no-op, and with a
   model it is a large, art-direction-changing cost.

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

- A Linux build of a DLSS 5 title (or an NVIDIA developer SDK) providing
  `libnvidia-ngx-dlssnr.so.310.x`; drop it in `user/dlss/` and re-run the probe.
- Or fix the NGX updater server-config download (`~/.config/nvidia-ngx-conf.json`, keys
  `allow_ngx_updater`, `ngx_models_path`) and let the driver fetch the model officially.
- Or, as a stopgap, the post-process route (`DLSS5VKLayer` + Wine helper with a user-supplied
  `nvngx_dlssnr.dll`) — experimental, colour + synthetic motion vectors only, UI included in the
  frame, and the DLL cannot be redistributed.

## References

- NVIDIA, *DLSS 5: 3D-Guided Neural Rendering* and the DLSS 5 FAQ (feature, inputs, controls).
- `NVIDIA/DLSS` — public SDK, feature enum (13 = RR, 18 reserved), Linux libraries.
- `y4my4my4m/OptiScaler_DLSSNR_Multipass_MFG` (`OptiScaler/dlssnr/`) — study reference for the
  Windows/Vulkan driving of the NR model; no code is taken from it.
- `bmitch87/DLSS5VKLayer` — the post-process layer route on Linux, with its own caveats.
- `/usr/share/doc/nvidia/html/ngx.html` — NGX core/updater configuration on Linux.
