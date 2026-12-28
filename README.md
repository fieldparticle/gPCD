# gPCD
# graphical Particle Collision Detection 

## $\color{red}{\text{Notice this is a project is under construction so the install will be brittle.}}$

The project currently runs only on MS-Windows. Install then follow this guide generate particle data sets
and run verification-Performance tests.

First run the install script which clones all of the dependcies 


Find the install directions here:

**NOTE:It is important to set paths correctly as the applcations use relative paths to find and write data.**
(paths can be changed in the configuration files if absloutly necessary.)

The heirachy is:

	[your root dir]+-|
			 +--- gPCD 
			 +--- gPCDData 
			 +--- gPCD3rdParty
			 	  +---VulkanSDK

### $\color{orange}{\text{This is the particle only version of the graphical Particle Collision Detection repository.}}$
### $\color{orange}{\text{This version is for performance testing, demonstrations, and software evaluation.}}$

# $\color{yellow}{\text{Running the Python Code to generate data.}}$


The stepwise process for using the software is as follows:

1. Open bash terminal and run 

```bash
cd <root drive>/gPCD/python
python Install_gPCD.py
```
2. Enter the root drive and directory (the default is J:/)
	The script will download the Vulkan dependencies and place them in <root drive>gPCDData


2. Create a directory in the same root named gPCD3rdPty

`<rootdir>/gPCD3rdPty`

3. Follow the directions for dowloading 3rd party dependencies in the ReadMe.md located in 
 
	3rd Party Installation instructions can be found here:

[Install Third Party Dependencies](InstallREADME.md)
	

4. Clone tne data directory in the same root named 

`<rootdir>/FPIBGData`

It will create the folowing directory structure

	[your root dir]gPCDData|
				+--- perfdataCFB 
				+--- perfdataPCD
				+--- perfdataPQD 
				+--- perfdataDUP

5. Open the Vullkan Project and compile ParticleOnly.exe as debug.

6. Run GenBenchData.exe to generate the three particle configuration data sets.

	GenBenchSets Instruction can be found here:

[Generate Benchmark Data](GenAppREADME.md)

7. Run particleOnly.exe in debug mode for the verification process. Three data sets will be created labelled as debug.

	Verification and Performance Instruction can be found here:

[Run Verification Data](VerifyAppREADME.md)

8. Run PerformanceData.exe on the debug data which will verify the number of particles, threads, and collsions.
	If there are problems the application will alert you and stop. Ascertian what went wrong and run until all data sets are verifgied.

[Run Performance Data](ParticleTestREADME.md)

9. Run particleOnly.exe in release mode for the performance process. 
Three data sets will be created labelled as release.

<<<<<<< HEAD
[Run Performance Analysis](PerformanceAppREADME.md)
=======
[Run Performance](PerformanceAppREADME.md)  **Link does not work for some reason - manually open PerformanceAppREADME.md**
>>>>>>> bcdb0ba3e7ab31da5a7dd98c80cf706e5721acae

10. Run PerformanceData.exe on the release data which will accumulate performance data and save it in a comma seperated performance file. 

