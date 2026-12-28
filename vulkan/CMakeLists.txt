cmake_minimum_required(VERSION 4.2)

if(CMAKE_SOURCE_DIR STREQUAL CMAKE_BINARY_DIR)
    message(FATAL_ERROR "Use an out-of-source build: cmake --preset vs2026-x64")
endif()

set(CMAKE_MSVC_RUNTIME_LIBRARY "MultiThreaded$<$<CONFIG:Debug>:Debug>")
project(ParticleOnly LANGUAGES C CXX)

# This solution runs from the checkout. Skip dependency install exports,
# including glslang's export of a non-installed SPIRV-Tools target.
set(CMAKE_SKIP_INSTALL_RULES ON)
set_property(GLOBAL PROPERTY USE_FOLDERS ON)
set_property(GLOBAL PROPERTY PREDEFINED_TARGETS_FOLDER CMake)

cmake_path(SET default_dependencies NORMALIZE
    "${CMAKE_CURRENT_SOURCE_DIR}/../../gPCD3rdParty")
set(GPCD_THIRD_PARTY_ROOT "${default_dependencies}" CACHE PATH
    "Local dependency sources prepared by Install_gPCD.py")
include(cmake/CheckDependencies.cmake)
include(cmake/Dependencies.cmake)
include(cmake/ParticleOnlySources.cmake)

add_executable(ParticleOnly ${particle_sources} ${particle_headers})
target_compile_features(ParticleOnly PRIVATE cxx_std_17)
set_property(DIRECTORY PROPERTY VS_STARTUP_PROJECT ParticleOnly)
source_group(TREE "${CMAKE_CURRENT_SOURCE_DIR}" FILES ${particle_sources} ${particle_headers})

# Both launch scripts expect the executable next to mps.cfg. Per-config
# directories prevent Visual Studio from appending Debug/ or Release/.
set(particle_run_dir "${CMAKE_CURRENT_SOURCE_DIR}/run/particleOnly")
set(PARTICLE_STUDY_FILE "${CMAKE_CURRENT_SOURCE_DIR}/sim/VerfPerf/VerfPerf.cfg"
    CACHE FILEPATH "Study file passed to ParticleOnly by the Visual Studio debugger")
set_target_properties(ParticleOnly PROPERTIES
    FOLDER Applications
    WIN32_EXECUTABLE OFF
    OUTPUT_NAME_DEBUG ParticleD
    OUTPUT_NAME_RELEASE ParticleR
    RUNTIME_OUTPUT_DIRECTORY_DEBUG "${particle_run_dir}"
    RUNTIME_OUTPUT_DIRECTORY_RELEASE "${particle_run_dir}"
    VS_DEBUGGER_WORKING_DIRECTORY "${particle_run_dir}"
    VS_DEBUGGER_COMMAND_ARGUMENTS "studyFile \"${PARTICLE_STUDY_FILE}\""
    PDB_OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/symbols/$<CONFIG>"
    MSVC_DEBUG_INFORMATION_FORMAT ProgramDatabase
    INTERPROCEDURAL_OPTIMIZATION_RELEASE OFF
)

# Preserve the legacy x64 definitions, including Release-only PARTICLE_ONLY.
# MSVC's CMake Release flags already supply NDEBUG.
target_compile_definitions(ParticleOnly PRIVATE
    _MBCS WIN32 WIN64 _CONSOLE _CRT_SECURE_NO_WARNINGS
    GLFW_INCLUDE_VULKAN VK_VERSION_1_3
    YY_USE_CONST YY_NO_UNISTD_H LIBCONFIG_EXPORTS
    $<$<CONFIG:Release>:PARTICLE_ONLY>
)

if(MSVC)
    target_compile_options(ParticleOnly PRIVATE
        /W3 /sdl
        $<$<COMPILE_LANGUAGE:CXX>:/permissive->
        $<$<AND:$<CONFIG:Debug>,$<COMPILE_LANGUAGE:CXX>>:/GR>
        $<$<CONFIG:Debug>:/Ob0>
        $<$<CONFIG:Debug>:/wd4800>
        $<$<CONFIG:Release>:/Gy>
        $<$<CONFIG:Release>:/Oi>
    )
    target_link_options(ParticleOnly PRIVATE
        /DEBUG
        $<$<CONFIG:Debug>:/STACK:10000000>
        $<$<CONFIG:Release>:/OPT:REF>
        $<$<CONFIG:Release>:/OPT:ICF>
        $<$<CONFIG:Release>:/LTCG:INCREMENTAL>
    )
endif()

target_include_directories(ParticleOnly PRIVATE src src_app src/libconfig)
target_link_libraries(ParticleOnly PRIVATE
    Vulkan::Vulkan glfw glm::glm-header-only GPUOpen::VulkanMemoryAllocator
    glslc shaderc_util shaderc Shlwapi
)

# call_glsl.cpp uses internal compiler headers in addition to the public API.
set(shaderc_root "${GPCD_THIRD_PARTY_ROOT}/shaderc")
set_property(SOURCE src/glsl/call_glsl.cpp APPEND PROPERTY INCLUDE_DIRECTORIES
    "${shaderc_root}"
    "${shaderc_root}/glslc/src"
    "${shaderc_root}/third_party/SPIRV-Tools/include"
)
