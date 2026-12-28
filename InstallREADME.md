# gPCD

These are the instruction for downloading and compiling third party dependencies.

## Part I - Download and compile 3rd party applications glm,VMA,glfw.

## $\color{red}{\text{Notice this is a project is under construction}}$
## $\color{red}{\text{so the install will be brittle.}}$
## $\color{red}{\text{The Visual C++ search directories referencvde the directoies here,}}$
## $\color{red}{\text{so it's important that they match}}$

# $\color{blue}{\text{Part 1 - Downloading dependecies}}$
1. Clone VMA to <drive>:/gPCD3rdParty/VMA

	Unzip in gPCD3rdParty as gPCD3rdParty/VMA (Chnage the full name to VMA)

	Get it here as zip: https://github.com/google/shaderc

	**It does not need to be compiled.**

2. Download Open G/L Window library (glfw)

	Unzip in gPCD3rdParty
	then remove version number so it's just glfw. 

	Get it here : https://www.glfw.org/

3. Open G/L Math library (glm)

	Unzip in gPCD3rdParty

	then remove version umber so it's just glm.

	Get it here: https://github.com/g-truc/glm.git

	It does not need to be built.

4. Download shaderc
	Unzip in gPCD3rdParty as gPCD3rdParty/shaderc

	Get it here zip: https://github.com/google/shaderc

5. Download google test and install in: 

		gPCD3rdParty/shaderc/third_party

	as 

		gPCD3rdParty/shaderc/third_party/googletest

	Get it here as zip: https://github.com/google/googletest

6. Download SPRIV-Tools 
    
		PIBG3rdPty/shaderc/third_party/

    as 

		gPCD3rdParty/shaderc/third_party/SPIRV-Tools

Get it here: https://github.com/KhronosGroup/SPIRV-Tools

7. Download regular expression library re2 and install in 
    
		PIBG3rdPty/shaderc/third_party/
	as 

    	gPCD3rdParty/shaderc/third_party/re2

Get it here: https://github.com/google/re2

8. Download 

    	SPRIV-Headers PIBG3rdPty/shaderc/third_party/
	as
		gPCD3rdParty/shaderc/third_party/SPIRV-Headers

	Get it here: https://github.com/KhronosGroup/SPIRV-Headers

9. Download glslang 

		PIBG3rdPty/shaderc/third_party/
	as 

		gPCD3rdParty/shaderc/third_party/glslang

	Get it here: https://github.com/KhronosGroup/glslang


10. Download Effcee to 
    
		PIBG3rdPty/shaderc/third_party/
	as 
		
		gPCD3rdParty/shaderc/third_party/effcee

	Get it here: https://github.com/google/effcee

11. Download Abseil C++ library 

		PIBG3rdPty/shaderc/third_party/
	as 

		gPCD3rdParty/shaderc/third_party/abseil_cpp

	NOTE: it installs as as abseil-cpp so change the name to abseil_cpp

	Get it here: https://github.com/abseil/abseil-cpp

# Updating-Compiling third party source

1. ## **IMPORTANT: **
	**Go to the directory:**

		gPCD\vulkan\src\glsl.

	**Copy and replace the following files**

		1. file_compiler.cc
		2. file_compiler.h
		3. main.cc

	**into**

		gPCD3rdPty/shaderc/glslc/src

(This provides an command line like interface with glslc)



1. Using the cmake gui set "where is the source code" to:
	
	gPCD3rdParty/glfw
    
in "Where to build the libraries" set this to:
	
	gPCD3rdParty/glfw/build

Then press "Configure" until there are no red colored lines 

Then press "Generate"

Then press "Open Project" which should open Visual C++

Or, navigate to 

	`gPCD3rdParty/glfw/build`
	
and open GLFW.sln.

Select "Debug" Version and build.

elect "Release" Version and build.

NOTE: The application looks for glfw3.lib. If it is a newer version then change 

`VisualC++->Properties->Linker->J:\gPCD3rdParty\glfw\build\src\Debug\glfw3.lib` 

to the glfw version.

NOTE: If you get undefined errors go to the glfw project and make sure this is set
	
	`VisualC++->Properties->C/C++/Code Generation/Multi-Threaded Debug (/MTd)`


NOTE: There is a good tutorial on Reddit if you experience problems building shaderc:
	https://www.reddit.com/r/vulkan/comments/m6wn5k/shaderc_step_by_step_build_on_visual_studio_2019/




9. Using the cmake gui set "where is the source code" to 
 
        `gPCD3rdParty/shaderc`

In 	"Where to build the libraries" set this to 

	`gPCD3rdParty/shaderc/build`

Then press "Configure"

Mark the check boxes beside:

		`SPRIV_SKIP_TESTS`
		and		
		`SHADERC_SKIP_EXAMPLES`
			
Then press "Generate"

	Press "Open Project" which should open the visual C++.
	or navigate to shaderc/build and open shaderc.sln

	In Visual C++ build solution in both release and debug.

