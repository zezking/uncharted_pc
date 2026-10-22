// SPDX-FileCopyrightText: Copyright 2026 bbport contributors
// SPDX-License-Identifier: GPL-2.0-or-later
//
// bbport: end-to-end smoke test for the Linux DLSS path, without the game.
//
// Loads out/libbbport_dlss.so exactly as the port does, configures it with NVIDIA's library in
// the same directory, creates a Vulkan device with the extensions NGX demands, initialises NGX
// and creates a DLSS feature. It answers "does DLSS work on this machine" in one command before
// a game run, and distinguishes a missing bridge, a missing NVIDIA library, a bad device and a
// failed feature creation.
//
// Build:
//   c++ -std=c++20 -O2 tools/dlss_bridge_smoke.cpp -Ithird_party/Vulkan-Headers/include \
//       -lvulkan -ldl -o out/dlss-bridge-smoke
//
// Run from the checkout root (after DLSS_SDK_ROOT=... bash build.sh):
//   ./out/dlss-bridge-smoke

#include <vulkan/vulkan.h>

#include <dlfcn.h>

#include <cstdio>
#include <cstring>
#include <filesystem>
#include <string>
#include <vector>

#include "gpu/dlss_bridge/bbport_dlss_bridge.h"

namespace {

void Log(int warning, const char* message) {
    std::printf("  %s%s\n", warning ? "warning: " : "", message ? message : "");
}

struct Gpu {
    VkInstance instance{VK_NULL_HANDLE};
    VkPhysicalDevice physical{VK_NULL_HANDLE};
    VkDevice device{VK_NULL_HANDLE};
    VkQueue queue{VK_NULL_HANDLE};
    VkCommandPool pool{VK_NULL_HANDLE};
    VkCommandBuffer cmd{VK_NULL_HANDLE};

    ~Gpu() {
        if (device != VK_NULL_HANDLE)
            vkDeviceWaitIdle(device);
        if (pool != VK_NULL_HANDLE)
            vkDestroyCommandPool(device, pool, nullptr);
        if (device != VK_NULL_HANDLE)
            vkDestroyDevice(device, nullptr);
        if (instance != VK_NULL_HANDLE)
            vkDestroyInstance(instance, nullptr);
    }

    bool CreateInstance(const VkExtensionProperties* required, uint32_t count) {
        std::vector<const char*> names;
        for (uint32_t i = 0; i < count; ++i)
            names.push_back(required[i].extensionName);
        VkApplicationInfo app{VK_STRUCTURE_TYPE_APPLICATION_INFO};
        app.apiVersion = VK_API_VERSION_1_3;
        VkInstanceCreateInfo create{VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO};
        create.pApplicationInfo = &app;
        create.enabledExtensionCount = uint32_t(names.size());
        create.ppEnabledExtensionNames = names.data();
        if (vkCreateInstance(&create, nullptr, &instance) != VK_SUCCESS)
            return false;

        uint32_t devices = 0;
        vkEnumeratePhysicalDevices(instance, &devices, nullptr);
        std::vector<VkPhysicalDevice> all(devices);
        vkEnumeratePhysicalDevices(instance, &devices, all.data());
        for (VkPhysicalDevice candidate : all) {
            VkPhysicalDeviceProperties props{};
            vkGetPhysicalDeviceProperties(candidate, &props);
            std::printf("  GPU: %s (vendor 0x%04X)\n", props.deviceName, props.vendorID);
            if (props.vendorID == 0x10DE && physical == VK_NULL_HANDLE)
                physical = candidate;
        }
        return physical != VK_NULL_HANDLE;
    }

    bool CreateDevice(const VkExtensionProperties* required, uint32_t count) {
        std::vector<const char*> names;
        for (uint32_t i = 0; i < count; ++i)
            names.push_back(required[i].extensionName);
        const float priority = 1.0f;
        VkDeviceQueueCreateInfo queue_info{VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO};
        queue_info.queueFamilyIndex = 0;
        queue_info.queueCount = 1;
        queue_info.pQueuePriorities = &priority;
        VkDeviceCreateInfo create{VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO};
        create.queueCreateInfoCount = 1;
        create.pQueueCreateInfos = &queue_info;
        create.enabledExtensionCount = uint32_t(names.size());
        create.ppEnabledExtensionNames = names.data();
        if (vkCreateDevice(physical, &create, nullptr, &device) != VK_SUCCESS)
            return false;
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

    bool Begin() {
        VkCommandBufferBeginInfo begin{VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO};
        return vkBeginCommandBuffer(cmd, &begin) == VK_SUCCESS;
    }

    void Submit() {
        vkEndCommandBuffer(cmd);
        VkSubmitInfo submit{VK_STRUCTURE_TYPE_SUBMIT_INFO};
        submit.commandBufferCount = 1;
        submit.pCommandBuffers = &cmd;
        vkQueueSubmit(queue, 1, &submit, VK_NULL_HANDLE);
        vkDeviceWaitIdle(device);
        vkResetCommandBuffer(cmd, 0);
    }
};

} // namespace

int main(int argc, char** argv) {
    const std::filesystem::path dir = argc > 1 ? std::filesystem::absolute(argv[1])
                                               : std::filesystem::absolute("out");
    const std::filesystem::path bridge = dir / "libbbport_dlss.so";
    const std::filesystem::path data = std::filesystem::absolute("user/dlss");

    std::printf("DLSS bridge smoke test\n  bridge: %s\n  data:   %s\n", bridge.c_str(),
                data.string().c_str());
    if (!std::filesystem::is_regular_file(bridge)) {
        std::printf("FAIL: %s is missing (build with DLSS_SDK_ROOT=...)\n", bridge.c_str());
        return 1;
    }

    void* module = dlopen(bridge.c_str(), RTLD_NOW | RTLD_LOCAL);
    if (!module) {
        std::printf("FAIL: %s\n", dlerror());
        return 1;
    }
    const auto get_api = reinterpret_cast<BbDlssGetApiFn>(dlsym(module, "BbDlssGetApi"));
    const BbDlssApi* api = get_api ? get_api() : nullptr;
    if (!api) {
        std::printf("FAIL: BbDlssGetApi not found\n");
        return 1;
    }
    std::printf("  bridge ABI %u\n", api->abi);

    std::error_code error;
    std::filesystem::create_directories(data, error);
    if (!api->Configure(dir.wstring().c_str(), data.wstring().c_str(), Log)) {
        std::printf("FAIL: Configure\n");
        return 1;
    }

    uint32_t count = 0;
    const VkExtensionProperties* instance_extensions{};
    if (!api->InstanceExtensions(&count, &instance_extensions)) {
        std::printf("FAIL: InstanceExtensions\n");
        return 1;
    }
    Gpu gpu;
    if (!gpu.CreateInstance(instance_extensions, count)) {
        std::printf("FAIL: no NVIDIA GPU (or vkCreateInstance)\n");
        return 1;
    }

    const VkExtensionProperties* device_extensions{};
    if (!api->DeviceExtensions(gpu.instance, gpu.physical, &count, &device_extensions)) {
        std::printf("FAIL: DeviceExtensions (the driver/GPU cannot do DLSS)\n");
        return 1;
    }
    if (!gpu.CreateDevice(device_extensions, count)) {
        std::printf("FAIL: vkCreateDevice with the NGX extensions\n");
        return 1;
    }
    if (!api->Initialize(gpu.instance, gpu.physical, gpu.device, vkGetInstanceProcAddr,
                         vkGetDeviceProcAddr)) {
        std::printf("FAIL: NGX initialization\n");
        return 1;
    }
    std::printf("  NGX initialised, frame generation max count: %d\n", api->FrameGenMaxCount());
    if (api->abi >= 3 && api->NrAvailable) {
        std::printf("  DLSS 5 Neural Rendering: %s\n",
                    api->NrAvailable() ? "available" : "model not installed");
    }

    const BbDlssFeature feature{1280, 720, 1920, 1080, 1, 0, 0, 0};
    gpu.Begin();
    const bool created = api->CreateFeature(gpu.cmd, &feature) != 0;
    gpu.Submit();
    std::printf("%s: DLSS feature 1280x720 -> 1920x1080\n", created ? "PASS" : "FAIL");
    if (created)
        api->ReleaseFeature();
    api->Shutdown();

    return created ? 0 : 1;
}
