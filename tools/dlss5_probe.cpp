// SPDX-FileCopyrightText: Copyright 2026 bbport contributors
// SPDX-License-Identifier: GPL-2.0-or-later
//
// bbport experimental: DLSS 5 Neural Rendering (NGX feature 18) feasibility probe.
//
// Answers, without the game running:
//   1. does this driver's NGX core know the Neural Rendering feature at all?
//   2. which Vulkan instance/device extensions does it demand?
//   3. can a feature handle actually be created - i.e. is a model module installed?
//
// (3) is the important one. NVIDIA's Linux NGX core ships with the driver
// (libnvidia-ngx.so.<driver>), but the models do not: Super Resolution comes from
// libnvidia-ngx-dlss.so.<ver> shipped with the game/SDK, and Neural Rendering needs
// libnvidia-ngx-dlssnr.so.<ver>, which no public package contains yet. The probe creates a
// Super Resolution feature as a control: when that succeeds on the same code path, a
// Neural Rendering failure means exactly one thing - the model is missing.
//
// Build (DLSS SDK from github.com/NVIDIA/DLSS, e.g. ~/.local/opt/dlss-sdk):
//   g++ -std=c++20 -O2 tools/dlss5_probe.cpp -o out/dlss5_probe
//       -I"$DLSS_SDK_ROOT/include" -Ithird_party/Vulkan-Headers/include
//       "$DLSS_SDK_ROOT/lib/Linux_x86_64/libnvsdk_ngx.a" -ldl -lvulkan
//
// Run from the checkout root. Extra arguments add model search directories, e.g. the
// directory holding a libnvidia-ngx-dlss.so.* (out/ of a bbport build) for the control.

#if __has_include(<nvsdk_ngx.h>)

#include <vulkan/vulkan.h>

// NVIDIA's headers are third-party and not warning-clean under -Wextra.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wmissing-field-initializers"
#include <nvsdk_ngx.h>
#include <nvsdk_ngx_vk.h>
#include <nvsdk_ngx_helpers_vk.h>
#pragma GCC diagnostic pop

#include <algorithm>
#include <cstdio>
#include <cstring>
#include <filesystem>
#include <string>
#include <vector>

namespace {

constexpr char ProjectId[] = "42359704-c9f3-4806-9fb5-d469000fdb8a";
constexpr char EngineVersion[] = "bbport-probe";
constexpr int FeatureNeuralRendering = 18; // NVSDK_NGX_Feature_Reserved18 in public headers
constexpr int FeatureSuperSampling = 1;    // control

void PrintResult(const char* what, NVSDK_NGX_Result result) {
    const wchar_t* text = GetNGXResultAsString(result);
    std::printf("%-42s 0x%08X %ls\n", what, unsigned(result), text ? text : L"");
}

const char* SupportName(NVSDK_NGX_Feature_Support_Result value) {
    switch (value) {
    case NVSDK_NGX_FeatureSupportResult_Supported:
        return "supported";
    case NVSDK_NGX_FeatureSupportResult_CheckNotPresent:
        return "feature check/query not present";
    case NVSDK_NGX_FeatureSupportResult_DriverVersionUnsupported:
        return "driver too old";
    case NVSDK_NGX_FeatureSupportResult_AdapterUnsupported:
        return "adapter unsupported";
    case NVSDK_NGX_FeatureSupportResult_OSVersionBelowMinimumSupported:
        return "OS too old";
    case NVSDK_NGX_FeatureSupportResult_NotImplemented:
        return "not implemented";
    default:
        return "unknown";
    }
}

void QueryCapability(NVSDK_NGX_Parameter* params, const char* name) {
    int as_int = 0;
    if (NVSDK_NGX_SUCCEED(params->Get(name, &as_int))) {
        std::printf("  %-40s = %d\n", name, as_int);
        return;
    }
    unsigned long long as_u64 = 0;
    if (NVSDK_NGX_SUCCEED(params->Get(name, &as_u64))) {
        std::printf("  %-40s = %llu\n", name, as_u64);
        return;
    }
    std::printf("  %-40s = <not present>\n", name);
}

struct Vulkan {
    VkInstance instance{VK_NULL_HANDLE};
    VkPhysicalDevice physical{VK_NULL_HANDLE};
    VkDevice device{VK_NULL_HANDLE};
    VkQueue queue{VK_NULL_HANDLE};
    VkCommandPool pool{VK_NULL_HANDLE};
    VkCommandBuffer cmd{VK_NULL_HANDLE};
    char name[256]{};

    ~Vulkan() {
        if (device != VK_NULL_HANDLE)
            vkDeviceWaitIdle(device);
        if (pool != VK_NULL_HANDLE)
            vkDestroyCommandPool(device, pool, nullptr);
        if (device != VK_NULL_HANDLE)
            vkDestroyDevice(device, nullptr);
        if (instance != VK_NULL_HANDLE)
            vkDestroyInstance(instance, nullptr);
    }

    bool CreateInstance(const std::vector<std::string>& instance_extensions) {
        VkApplicationInfo app{VK_STRUCTURE_TYPE_APPLICATION_INFO};
        app.pApplicationName = "bbport dlss5 probe";
        app.apiVersion = VK_API_VERSION_1_3;
        std::vector<const char*> instance_names;
        for (const auto& name : instance_extensions)
            instance_names.push_back(name.c_str());
        VkInstanceCreateInfo create{VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO};
        create.pApplicationInfo = &app;
        create.enabledExtensionCount = uint32_t(instance_names.size());
        create.ppEnabledExtensionNames = instance_names.data();
        if (vkCreateInstance(&create, nullptr, &instance) != VK_SUCCESS) {
            std::printf("vkCreateInstance failed\n");
            return false;
        }

        uint32_t count = 0;
        vkEnumeratePhysicalDevices(instance, &count, nullptr);
        std::vector<VkPhysicalDevice> devices(count);
        vkEnumeratePhysicalDevices(instance, &count, devices.data());
        for (VkPhysicalDevice candidate : devices) {
            VkPhysicalDeviceProperties props{};
            vkGetPhysicalDeviceProperties(candidate, &props);
            std::printf("  physical device: %s (vendor 0x%04X)\n", props.deviceName, props.vendorID);
            if (props.vendorID == 0x10DE && physical == VK_NULL_HANDLE) {
                physical = candidate;
                std::snprintf(name, sizeof(name), "%s", props.deviceName);
            }
        }
        if (physical == VK_NULL_HANDLE) {
            std::printf("  no NVIDIA physical device\n");
            return false;
        }
        return true;
    }

    bool CreateDevice(const std::vector<std::string>& device_extensions) {
        std::vector<const char*> device_names;
        for (const auto& name : device_extensions)
            device_names.push_back(name.c_str());
        const float priority = 1.0f;
        VkDeviceQueueCreateInfo queue_info{VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO};
        queue_info.queueFamilyIndex = 0;
        queue_info.queueCount = 1;
        queue_info.pQueuePriorities = &priority;
        VkDeviceCreateInfo device_create{VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO};
        device_create.queueCreateInfoCount = 1;
        device_create.pQueueCreateInfos = &queue_info;
        device_create.enabledExtensionCount = uint32_t(device_names.size());
        device_create.ppEnabledExtensionNames = device_names.data();
        if (vkCreateDevice(physical, &device_create, nullptr, &device) != VK_SUCCESS) {
            std::printf("  vkCreateDevice failed (missing NGX device extension?)\n");
            return false;
        }
        vkGetDeviceQueue(device, 0, 0, &queue);

        VkCommandPoolCreateInfo pool_info{VK_STRUCTURE_TYPE_COMMAND_POOL_CREATE_INFO};
        pool_info.queueFamilyIndex = 0;
        if (vkCreateCommandPool(device, &pool_info, nullptr, &pool) != VK_SUCCESS)
            return false;
        VkCommandBufferAllocateInfo alloc{VK_STRUCTURE_TYPE_COMMAND_BUFFER_ALLOCATE_INFO};
        alloc.commandPool = pool;
        alloc.level = VK_COMMAND_BUFFER_LEVEL_PRIMARY;
        alloc.commandBufferCount = 1;
        return vkAllocateCommandBuffers(device, &alloc, &cmd) == VK_SUCCESS;
    }

    bool Submit() {
        VkCommandBufferBeginInfo begin{VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO};
        begin.flags = VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT;
        if (vkBeginCommandBuffer(cmd, &begin) != VK_SUCCESS)
            return false;
        // NGX records its initialization work into cmd between begin and end.
        return true;
    }

    void EndAndWait() {
        vkEndCommandBuffer(cmd);
        VkSubmitInfo submit{VK_STRUCTURE_TYPE_SUBMIT_INFO};
        submit.commandBufferCount = 1;
        submit.pCommandBuffers = &cmd;
        vkQueueSubmit(queue, 1, &submit, VK_NULL_HANDLE);
        vkDeviceWaitIdle(device);
        vkResetCommandBuffer(cmd, 0);
    }
};

struct SearchPaths {
    std::vector<std::wstring> dirs;
    std::vector<const wchar_t*> pointers;
    std::wstring data;

    void Build(const std::filesystem::path& data_dir) {
        data = data_dir.wstring();
        for (auto& dir : dirs)
            pointers.push_back(dir.c_str());
        pointers.push_back(data.c_str());
    }
};

NVSDK_NGX_FeatureDiscoveryInfo MakeDiscovery(const SearchPaths& paths,
                                             const NVSDK_NGX_FeatureCommonInfo& common,
                                             int feature) {
    NVSDK_NGX_FeatureDiscoveryInfo info{};
    info.SDKVersion = NVSDK_NGX_Version_API;
    info.FeatureID = static_cast<NVSDK_NGX_Feature>(feature);
    info.Identifier.IdentifierType = NVSDK_NGX_Application_Identifier_Type_Project_Id;
    info.Identifier.v.ProjectDesc.ProjectId = ProjectId;
    info.Identifier.v.ProjectDesc.EngineType = NVSDK_NGX_ENGINE_TYPE_CUSTOM;
    info.Identifier.v.ProjectDesc.EngineVersion = EngineVersion;
    info.ApplicationDataPath = paths.data.c_str();
    info.FeatureInfo = &common;
    return info;
}

} // namespace

int main(int argc, char** argv) {
    const auto data_dir = std::filesystem::absolute("out/dlss5-probe-data");
    std::error_code ec;
    std::filesystem::create_directories(data_dir, ec);

    SearchPaths paths;
    paths.dirs.push_back(std::filesystem::absolute("out").wstring());
    for (int i = 1; i < argc; ++i)
        paths.dirs.push_back(std::filesystem::absolute(argv[i]).wstring());
    paths.Build(data_dir);

    NVSDK_NGX_FeatureCommonInfo common{};
    common.PathListInfo.Path = paths.pointers.data();
    common.PathListInfo.Length = uint32_t(paths.pointers.size());
    common.LoggingInfo.LoggingCallback = [](const char* message, NVSDK_NGX_Logging_Level level,
                                            NVSDK_NGX_Feature) {
        std::printf("    ngx[%d]: %s\n", int(level), message ? message : "");
    };
    common.LoggingInfo.MinimumLoggingLevel = NVSDK_NGX_LOGGING_LEVEL_ON;
    common.LoggingInfo.DisableOtherLoggingSinks = true;

    std::printf("bbport DLSS 5 Neural Rendering probe\n");
    std::printf("  model search path:");
    for (const auto& dir : paths.dirs)
        std::printf(" %s", std::filesystem::path(dir).string().c_str());
    std::printf("\n  data path: %s\n\n", data_dir.string().c_str());

    std::printf("installed NGX model modules:\n");
    for (const auto& dir : paths.dirs) {
        std::error_code iterate;
        for (const auto& entry : std::filesystem::directory_iterator(dir, iterate)) {
            const std::string name = entry.path().filename().string();
            if (name.rfind("libnvidia-ngx-", 0) == 0)
                std::printf("  %s\n", entry.path().string().c_str());
        }
    }
    std::printf("\n");

    // Instance extensions are shared by every NGX feature; query before creation.
    std::vector<std::string> instance_extensions;
    for (const int feature : {FeatureSuperSampling, FeatureNeuralRendering}) {
        const auto discovery = MakeDiscovery(paths, common, feature);
        uint32_t count = 0;
        VkExtensionProperties* exts = nullptr;
        const NVSDK_NGX_Result result = NVSDK_NGX_VULKAN_GetFeatureInstanceExtensionRequirements(
            &discovery, &count, &exts);
        std::printf("feature %d instance extension requirements: 0x%08X\n", feature, unsigned(result));
        for (uint32_t i = 0; result == NVSDK_NGX_Result_Success && i < count; ++i) {
            std::printf("    %s (v%u)\n", exts[i].extensionName, exts[i].specVersion);
            if (std::find(instance_extensions.begin(), instance_extensions.end(),
                          std::string(exts[i].extensionName)) == instance_extensions.end())
                instance_extensions.emplace_back(exts[i].extensionName);
        }
    }

    Vulkan vulkan;
    if (!vulkan.CreateInstance(instance_extensions))
        return 1;

    std::vector<std::string> device_extensions;
    for (const int feature : {FeatureSuperSampling, FeatureNeuralRendering}) {
        const auto discovery = MakeDiscovery(paths, common, feature);
        NVSDK_NGX_FeatureRequirement requirement{};
        const NVSDK_NGX_Result requirements = NVSDK_NGX_VULKAN_GetFeatureRequirements(
            vulkan.instance, vulkan.physical, &discovery, &requirement);
        PrintResult("GetFeatureRequirements", requirements);
        if (requirements == NVSDK_NGX_Result_Success) {
            std::printf("    feature %d: %s, min arch %u, min OS '%s'\n", feature,
                        SupportName(requirement.FeatureSupported), requirement.MinHWArchitecture,
                        requirement.MinOSVersion);
        }
        uint32_t count = 0;
        VkExtensionProperties* exts = nullptr;
        const NVSDK_NGX_Result result = NVSDK_NGX_VULKAN_GetFeatureDeviceExtensionRequirements(
            vulkan.instance, vulkan.physical, &discovery, &count, &exts);
        std::printf("  feature %d device extensions: 0x%08X\n", feature, unsigned(result));
        for (uint32_t i = 0; result == NVSDK_NGX_Result_Success && i < count; ++i) {
            std::printf("    %s (v%u)\n", exts[i].extensionName, exts[i].specVersion);
            if (std::find(device_extensions.begin(), device_extensions.end(),
                          std::string(exts[i].extensionName)) == device_extensions.end())
                device_extensions.emplace_back(exts[i].extensionName);
        }
    }
    std::printf("\n");
    if (!vulkan.CreateDevice(device_extensions))
        return 1;
    Vulkan& gpu = vulkan;

    PrintResult("NGX init",
                NVSDK_NGX_VULKAN_Init_with_ProjectID(
                    ProjectId, NVSDK_NGX_ENGINE_TYPE_CUSTOM, EngineVersion, paths.data.c_str(),
                    gpu.instance, gpu.physical, gpu.device, vkGetInstanceProcAddr,
                    vkGetDeviceProcAddr, &common));

    NVSDK_NGX_Parameter* capabilities{};
    PrintResult("capability parameters", NVSDK_NGX_VULKAN_GetCapabilityParameters(&capabilities));
    if (capabilities) {
        QueryCapability(capabilities, NVSDK_NGX_Parameter_SuperSampling_Available);
        QueryCapability(capabilities, "DLSSNR.Available");
        QueryCapability(capabilities, "DLSSNR.NeedsUpdatedDriver");
        QueryCapability(capabilities, "DLSSNR.MinDriverVersionMajor");
        QueryCapability(capabilities, "DLSSNR.MinDriverVersionMinor");
        QueryCapability(capabilities, "DLSSNR.FeatureInitResult");
    }
    std::printf("\n");

    for (const int feature : {FeatureSuperSampling, FeatureNeuralRendering}) {
        std::printf("creating feature %d (%s)\n", feature,
                    feature == FeatureNeuralRendering ? "neural rendering" : "super sampling");
        NVSDK_NGX_Parameter* params{};
        if (!NVSDK_NGX_SUCCEED(NVSDK_NGX_VULKAN_AllocateParameters(&params))) {
            std::printf("  AllocateParameters failed\n");
            continue;
        }
        const int in_w = 1280, in_h = 720, out_w = 1920, out_h = 1080;
        params->Set(NVSDK_NGX_Parameter_Width, in_w);
        params->Set(NVSDK_NGX_Parameter_Height, in_h);
        params->Set(NVSDK_NGX_Parameter_OutWidth, out_w);
        params->Set(NVSDK_NGX_Parameter_OutHeight, out_h);
        params->Set(NVSDK_NGX_Parameter_Reset, 1u);
        params->Set(NVSDK_NGX_Parameter_PerfQualityValue, 1);
        params->Set(NVSDK_NGX_Parameter_DLSS_Feature_Create_Flags, 0u);

        gpu.Submit();
        NVSDK_NGX_Handle* handle{};
        const NVSDK_NGX_Result result =
            NVSDK_NGX_VULKAN_CreateFeature1(gpu.device, gpu.cmd,
                                            static_cast<NVSDK_NGX_Feature>(feature), params,
                                            &handle);
        gpu.EndAndWait();
        PrintResult("  CreateFeature1", result);
        if (handle)
            NVSDK_NGX_VULKAN_ReleaseFeature(handle);
        NVSDK_NGX_VULKAN_DestroyParameters(params);
        std::printf("\n");
    }

    NVSDK_NGX_VULKAN_Shutdown1(gpu.device);
    return 0;
}

#else

// clangd/IDE builds without the SDK include path land here instead of cascading "unknown type"
// errors. Building the probe for real passes -I"$DLSS_SDK_ROOT/include" (see the header comment).
#include <cstdio>

int main() {
    std::fprintf(stderr,
                 "dlss5_probe was built without the NVIDIA DLSS SDK.\n"
                 "Rebuild with -I\"$DLSS_SDK_ROOT/include\" and "
                 "-Ithird_party/Vulkan-Headers/include.\n");
    return 2;
}

#endif
