
###############################################################
## Preamble to every script. Will append the shared directory #
import sys                                                    #  
import os                                                     #
from pathlib import Path

syspth = sys.path                                             #
cwd = os.path.dirname(os.path.abspath(__file__))
os.chdir(cwd)
print(cwd)                          #
#shrddir = cwd + "\\python\\shared"                            #
#sys.path.append(shrddir)           
#shrddir = cwd + "\\python\\test"                            #
#sys.path.append(shrddir)           
sys.path.insert(0, r"J:\gPCD")
import getpass                                                #
#print(getpass.getuser())                                      #
guser = getpass.getuser()                            #
# Now do imports                                              #
###############################################################
from gbase.ParticleBase import *
from install_utilities import *
## Create a base class.
bc = ParticleBase("FrontEnd")
#print("Hello World\n", file=sys.stdout)
bc.Create("ParticleUtil.cfg",'make_data_dirs.log')
#print(bc.cfg.config)
sdir = input("Enter root drive to hold the system [J:]: ").strip() or r"J:"
print(f"Data directory: {sdir}")
root = Path(sdir)
config = bc.cfg.config

for key, folder in {
    "pbqrt_src": "/gPCDData/perfDataPQBR",
    "pbqrt_out": "/gPCDData/perfDataPQBRT",
    "pbqt_src": "/gPCDData/perfDataPQB",
    "pbqt_out": "/gPCDData/perfDataPQBT",
    'thirdptydir': "/gPCD3rdParty"
}.items():
    directory = root / folder
    create_data_dir(directory)
    config[key] = directory.as_posix()

config["input_data_dir"] = config["pbqrt_src"]
for key in ("pbqrt", "pbqt"):
    filename = Path(config[key]).name
    config[key] = (Path(config[key + "_out"]) / filename).as_posix()

bc.cfg.updateCfg()
#==================== SHADERC
errorCode = CloneRepository(
    "https://github.com/google/shaderc",
    sdir+r"\\gPCD3rdParty\\shaderc"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")

#==================== VMA https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator.git

errorCode = CloneRepository(
    "https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator.git",
    sdir+r"\\gPCD3rdParty\\VMA"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")

#==================== VMA https://github.com/glfw/glfw.git    

errorCode = CloneRepository(
    "https://github.com/glfw/glfw.git",
    sdir+r"\\gPCD3rdParty\\glfw"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== glm https://github.com/g-truc/glm.git

errorCode = CloneRepository(
    "https://github.com/g-truc/glm.git",
    sdir+r"\\gPCD3rdParty\\glm"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== google test https://github.com/google/googletest.git to gPCD3rdParty/shaderc/third_party/googletest`

errorCode = CloneRepository(
    "https://github.com/google/googletest.git",
    sdir+r"/gPCD3rdParty/shaderc/third_party/googletest"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")
#==================== SPIRV-Tools https://github.com/KhronosGroup/SPIRV-Tools to gPCD3rdParty/shaderc/third_party/SPIRV-Tools`

errorCode = CloneRepository(
    "https://github.com/KhronosGroup/SPIRV-Tools",
    sdir+r"/gPCD3rdParty/shaderc/third_party/SPIRV-Tools"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== regular expression lib https://github.com/google/re2 to gPCD3rdPty/shaderc/third_party/re2

errorCode = CloneRepository(
    "https://github.com/google/re2",
    sdir+r"/gPCD3rdParty/shaderc/third_party/re2"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== SPRIV-Headers https://github.com/KhronosGroup/SPIRV-Headers to gPCD3rdPty/shaderc/third_party/SPIRV-Headers

errorCode = CloneRepository(
    "https://github.com/KhronosGroup/SPIRV-Headers",
    sdir+r"/gPCD3rdParty/shaderc/third_party/SPIRV-Headers"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== glslang https://github.com/KhronosGroup/glslang to gPCD3rdPty/shaderc/third_party/glslang

errorCode = CloneRepository(
    "https://github.com/KhronosGroup/glslang",
    sdir+r"/gPCD3rdParty/shaderc/third_party/glslang"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")



#==================== Effcee https://github.com/google/effcee to gPCD3rdPty/shaderc/third_party/abseil_cpp
errorCode = CloneRepository(
    "https://github.com/google/effcee",
    sdir+r"/gPCD3rdParty/shaderc/third_party/effcee"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== abseil-cpp https://github.com/abseil/abseil-cpp to gPCD3rdPty/shaderc/third_party/abseil_cpp

errorCode = CloneRepository(
    "https://github.com/abseil/abseil-cpp",
    sdir+r"/gPCD3rdParty/shaderc/third_party/abseil_cpp"
)

if errorCode != 0:
    print(f"Clone of shaderc failed: {errorCode}")


#==================== Copy shaderc files for in program compilation
errorCode = copy_file(sdir+r"/gPCD/vulkan/src/glsl/file_compiler.cc", sdir+r"/gPCD3rdParty/shaderc/glslc/src")

if errorCode != 0:
    print(f"Copy failed with error code {errorCode}")

    #==================== Copy shaderc files for in program compilation
errorCode = copy_file(sdir+r"/gPCD/vulkan/src/glsl/file_compiler.h", sdir+r"/gPCD3rdParty/shaderc/glslc/src")

if errorCode != 0:
    print(f"Copy failed with error code {errorCode}")

    #==================== Copy shaderc files for in program compilation
errorCode = copy_file(sdir+r"/gPCD/vulkan/src/glsl/main.cc", sdir+r"/gPCD3rdParty/shaderc/glslc/src")

if errorCode != 0:
    print(f"Copy failed with error code {errorCode}")