// SPDX-FileCopyrightText: Copyright 2026 IFreemz, bbport contributors
// SPDX-License-Identifier: GPL-2.0-or-later
//
// bbport: NVIDIA DLSS Super Resolution through the optional DLSS bridge (gpu/dlss_bridge, MIT),
// loaded at run time: libbbport_dlss.so / bbport_dlss.dll next to bb-probe, with NVIDIA's
// libnvidia-ngx-dlss.so.<version> / nvngx_dlss.dll. The port itself contains no NVIDIA code;
// without the bridge, on other GPUs or with BB_DLSS=0 nothing changes. Frame Generation
// (nvngx_dlssg) is Windows-only. Adapted from IFreemz/shadPS4-Bloodborne-DLSS-FSR (vk_dlss_ngx).

#pragma once

#include <memory>
#include <string>
#include <vector>

#include "common/types.h"
#include "video_core/renderer_vulkan/vk_common.h"

namespace Vulkan {

class Dlss {
public:
    /// The process-wide instance, or null when the DLLs are absent or BB_DLSS=0.
    static Dlss* Get();
    ~Dlss();

    /// Instance and device creation: adds what NGX needs (or disables DLSS when it is missing).
    void AppendInstanceExtensions(std::vector<const char*>& enabled);
    void AppendDeviceExtensions(vk::Instance instance, vk::PhysicalDevice physical,
                                std::vector<const char*>& enabled);
    /// After the device exists.
    void Initialize(vk::Instance instance, vk::PhysicalDevice physical, vk::Device device);
    void Shutdown();

    [[nodiscard]] bool Available() const;
    /// Why DLSS cannot run on this system (empty when it can, or before device creation).
    [[nodiscard]] std::string Problem() const;

    struct Resource {
        vk::Image image;
        vk::ImageView view;
        vk::Format format;
        vk::ImageAspectFlags aspect;
        u32 width, height;
    };
    struct FeatureDesc {
        u32 input_width, input_height, output_width, output_height;
        int quality;
        bool hdr;
        bool operator==(const FeatureDesc&) const = default;
    };
    struct Frame {
        Resource color, depth, motion, output;
        float jitter_x, jitter_y;
        bool reset;
        float frame_ms;
        float sharpness;
    };

    /// DLSS quality mode for an output/render size ratio (0 DLAA .. 4 Ultra Performance).
    static int QualityForScale(float scale);
    [[nodiscard]] bool HasFeature(const FeatureDesc& desc) const;
    /// Records the feature creation. The GPU must be done with the previous one.
    bool CreateFeature(vk::CommandBuffer command, const FeatureDesc& desc);
    bool Evaluate(vk::CommandBuffer command, const Frame& frame);
    void ReleaseFeature();

    // DLSS Frame Generation (nvngx_dlssg.dll, GeForce RTX 40 and newer).

    /// Frames it can generate per pair of rendered frames: 0 none, 1 (2x), 3 (4x, RTX 50).
    [[nodiscard]] int FrameGenMaxCount() const;
    struct FrameGenDesc {
        u32 width, height; ///< backbuffer
        vk::Format format;
        u32 render_width, render_height; ///< depth and motion vectors
        bool operator==(const FrameGenDesc&) const = default;
    };
    struct FrameGenFrame {
        Resource backbuffer, depth, motion, output; ///< General layout
        Resource hudless; ///< the backbuffer before the UI, General; image null when none
        float jitter_x, jitter_y;
        float camera_near, camera_far, camera_fov;
        bool depth_inverted;
        bool reset;
        u32 count, index; ///< generated frames for this pair, and which one (1-based)
    };
    [[nodiscard]] bool HasFrameGen(const FrameGenDesc& desc) const;
    /// Records the feature creation. The GPU must be done with the previous one.
    bool CreateFrameGen(vk::CommandBuffer command, const FrameGenDesc& desc);
    bool EvaluateFrameGen(vk::CommandBuffer command, const FrameGenFrame& frame);
    void ReleaseFrameGen();

    // DLSS 5 Neural Rendering (NGX feature 18). NVIDIA's model library (libnvidia-ngx-dlssnr.so.*,
    // nvngx_dlssnr.dll) is not part of the public SDK: without it every call here is a no-op.
    // The pass keeps the resolution - it re-shades an already upscaled frame.

    [[nodiscard]] bool NrAvailable() const;
    struct NrDesc {
        u32 width, height;
        bool hdr;
        bool depth_inverted;
        bool operator==(const NrDesc&) const = default;
    };
    [[nodiscard]] bool HasNr(const NrDesc& desc) const;
    /// Records the feature creation. The GPU must be done with the previous one.
    bool CreateNr(vk::CommandBuffer command, const NrDesc& desc);
    struct NrFrame {
        Resource color, depth, motion, output; ///< output must differ from color
        float jitter_x, jitter_y;
        bool reset;
        float frame_ms;
    };
    bool EvaluateNr(vk::CommandBuffer command, const NrFrame& frame);
    void ReleaseNr();

private:
    Dlss();
    struct Impl;
    std::unique_ptr<Impl> impl;
};

} // namespace Vulkan
