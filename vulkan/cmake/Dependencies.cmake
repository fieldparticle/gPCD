# Some nested projects set their own Visual Studio folders. Group their
# build targets by project without maintaining a list of internal libraries.
function(group_dependency_targets directory folder)
    get_property(targets DIRECTORY "${directory}" PROPERTY BUILDSYSTEM_TARGETS)
    foreach(target IN LISTS targets)
        set_property(TARGET "${target}" PROPERTY FOLDER "Dependencies/${folder}")
    endforeach()
    get_property(children DIRECTORY "${directory}" PROPERTY SUBDIRECTORIES)
    foreach(child IN LISTS children)
        group_dependency_targets("${child}" "${folder}")
    endforeach()
endfunction()

# Scope third-party options to these subprojects. Each one gets its own
# binary directory, even though the source trees live outside this repo.
function(add_particle_dependencies)
    set(CMAKE_POLICY_DEFAULT_CMP0077 NEW)
    set(BUILD_SHARED_LIBS OFF)
    set(deps "${CMAKE_CURRENT_BINARY_DIR}/deps")

    set(CMAKE_FOLDER "Dependencies/GLFW")
    set(GLFW_BUILD_EXAMPLES OFF)
    set(GLFW_BUILD_TESTS OFF)
    set(GLFW_BUILD_DOCS OFF)
    set(GLFW_INSTALL OFF)
    set(USE_MSVC_RUNTIME_LIBRARY_DLL OFF)
    add_subdirectory("${GPCD_THIRD_PARTY_ROOT}/glfw" "${deps}/glfw" EXCLUDE_FROM_ALL)

    set(CMAKE_FOLDER "Dependencies")
    set(GLM_BUILD_LIBRARY OFF)
    set(GLM_BUILD_TESTS OFF)
    set(GLM_BUILD_INSTALL OFF)
    add_subdirectory("${GPCD_THIRD_PARTY_ROOT}/glm" "${deps}/glm" EXCLUDE_FROM_ALL)

    set(VMA_ENABLE_INSTALL OFF)
    set(VMA_BUILD_SAMPLES OFF)
    set(VMA_BUILD_DOCUMENTATION OFF)
    add_subdirectory("${GPCD_THIRD_PARTY_ROOT}/VMA" "${deps}/VMA" EXCLUDE_FROM_ALL)

    # Let the installed shaderc project build its own glslang and SPIR-V
    # dependencies. Its glslc library includes the customized file_compiler.cc.
    set(CMAKE_FOLDER "Dependencies/Shaderc")
    set(SHADERC_ENABLE_SHARED_CRT OFF)
    set(SHADERC_SKIP_TESTS ON)
    set(SHADERC_SKIP_EXAMPLES ON)
    set(SHADERC_SKIP_EXECUTABLES ON)
    set(SHADERC_SKIP_INSTALL ON)
    set(SHADERC_SKIP_COPYRIGHT_CHECK ON)
    set(SPIRV_SKIP_EXECUTABLES ON)
    set(GLSLANG_TESTS OFF)
    set(ENABLE_GLSLANG_BINARIES OFF)
    add_subdirectory("${GPCD_THIRD_PARTY_ROOT}/shaderc" "${deps}/shaderc" EXCLUDE_FROM_ALL)
    group_dependency_targets("${deps}/shaderc/third_party/glslang" glslang)
    group_dependency_targets("${deps}/shaderc/third_party/spirv-tools" SPIRV-Tools)
endfunction()

add_particle_dependencies()

# Plain library names silently become linker searches if a target is missing.
foreach(required IN ITEMS glfw glslc shaderc_util shaderc)
    if(NOT TARGET "${required}")
        message(FATAL_ERROR "The local dependency build did not define ${required}")
    endif()
endforeach()
