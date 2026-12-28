# Check local inputs without downloading or changing third-party sources.
foreach(component IN ITEMS glfw glm VMA shaderc shaderc/third_party/glslang
                           shaderc/third_party/SPIRV-Tools shaderc/third_party/SPIRV-Headers)
    if(NOT EXISTS "${GPCD_THIRD_PARTY_ROOT}/${component}/CMakeLists.txt")
        message(FATAL_ERROR
            "Missing ${GPCD_THIRD_PARTY_ROOT}/${component}/CMakeLists.txt. "
            "Check GPCD_THIRD_PARTY_ROOT and the installation.")
    endif()
endforeach()

foreach(filename IN ITEMS file_compiler.cc file_compiler.h main.cc)
    set(original "${CMAKE_CURRENT_SOURCE_DIR}/src/glsl/${filename}")
    set(installed "${GPCD_THIRD_PARTY_ROOT}/shaderc/glslc/src/${filename}")
    if(NOT EXISTS "${original}" OR NOT EXISTS "${installed}")
        message(FATAL_ERROR "Missing custom shaderc input. Check both paths:\n${original}\n${installed}")
    endif()
    file(SHA256 "${original}" original_hash)
    file(SHA256 "${installed}" installed_hash)
    if(NOT original_hash STREQUAL installed_hash)
        message(FATAL_ERROR "Custom shaderc files differ:\n${original}\n${installed}")
    endif()
    set_property(DIRECTORY APPEND PROPERTY CMAKE_CONFIGURE_DEPENDS "${original}" "${installed}")
endforeach()

set(Vulkan_ROOT "${GPCD_THIRD_PARTY_ROOT}/VulkanSDK")
find_package(Vulkan REQUIRED)
find_package(Python 3 REQUIRED COMPONENTS Interpreter)
