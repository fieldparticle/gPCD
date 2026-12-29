
/*******************************************************************
%***      C PROPRIETARY SOURCE FILE IDENTIFICATION               ***
%*******************************************************************
% $Author: jb $
%
% $Date: 2023-06-12 16:17:58 -0400 (Mon, 12 Jun 2023) $
% $HeadURL: https://jbworkstation/svn/svnrootr5/svnvulcan/src_app/mps/main.cpp $
% $Id: main.cpp 31 2023-06-12 20:17:58Z jb $
%*******************************************************************
%***                         DESCRIPTION                         ***
%*******************************************************************
@doc
@module
			@author: Jackie Michael Bell<nl>
			COPYRIGHT <cp> Jackie Michael Bell<nl>
			Property of Jackie Michael Bell<rtm>. All Rights Reserved.<nl>
			This source code file contains proprietary<nl>
			and confidential information.<nl>


@head3 		Description. |
@normal


********************************************************************
%***                     SVN CHANGE RECORD                       ***
%*******************************************************************
%*$Revision: 31 $
%*
%*
%******************************************************************/

#include "VulkanObj/VulkanApp.hpp"
#include "windows.h"
#include "particleOnly/ExternalProcess.hpp"
MsgStream			mout;
ConfigObj*			CfgTst;
ConfigObj*			MpsApp;
ConfigObj*			CfgApp;

int ParseCommandLine(int argc, const char* argv[], ConfigObj* cfg_file);
#include "tcpip/TCPSObj.hpp"
#include "tcpip/TCPCObj.hpp"


int main(int argc, const char* argv[]) try
{

	// Get current path 
	std::filesystem::path cwd = std::filesystem::current_path();
	// Initialize mout
	mout.Init("particle.log", "Particle");

	mout << "Starting...\r\n" << ende;
		
	mout << "Working Directory :" << cwd.string().c_str() << ende;
	// If the are command line options replace items ithe config file
	bool test = true;

	// allocate and create the main config file
	MpsApp = new ConfigObj;
	config_init(&MpsApp->m_cfg);
	//MpsApp->Create("mps.cfg");

	// Parse command line.
	// The config items in command line are modified or added to MpsApp
	// so to open the run code confgiuration file CfgApp
	if (ParseCommandLine(argc, argv, MpsApp) != 0)
		return 1;
	mout << "Opening study file:" << MpsApp->GetString("studyFile", true) << ende;

	// Create CfgApp based on the studyfile 
	CfgApp = new ConfigObj;
	CfgApp->Create(MpsApp->GetString("studyFile", true));

	//Create the config that will hold the data from *.tst files
	CfgTst = new ConfigObj;
		
	// Create a new performance object
	PerfObj* pf = new PerfObj();
	pf->Create();
	
	// Check working directory
	mout << "Working Directory :" << cwd.string().c_str() << ende;
	TCPObj* tcps = nullptr;
	bool video_cap = false;
	std::string video_cap_dir = {};
	std::string video_app_path = {};
	std::string video_exe = {};
	std::string video_cmd_line = {};
	ExternalProcess vid_proc;
	// Need to go to settings->System->Display->Graphics
	// Down to GPU Prefernce Set to High performance
	SetPriorityClass(GetCurrentProcess(), REALTIME_PRIORITY_CLASS);
	int ret = 0;
	// If the auto flag is set this will be a verf-perf run
	if (CfgApp->GetBool("application.doAuto", true) == true)
	{
		mout << "Do study :" << ende;
		int ret = pf->DoStudy(nullptr, nullptr, false);
		if (ret == 3 || ret == 0)
		{
			return 0;
		}
		else
			return ret;

	}
	// This is a single simulation file
	else
	{
		// Get the name of the simulation file *.tst that was created by the generation software
		
		std::string testfile = CfgApp->GetString("application.testfile", true);
#if 0
		std::ofstream ostrm(testfile, std::ofstream::in | std::ofstream::app);
		if (!ostrm.is_open())
		{
			std::string rpt = "Failed to open file:" + testfile;
			throw std::runtime_error(rpt.c_str());
		}
#endif
		CfgTst->Create(testfile);
		
		if (CfgApp->CheckKey("application.video_cap"))
		{
			video_cap = CfgApp->GetBool("application.video_cap", true);
			if (video_cap == true)
			{
				video_cap_dir = CfgApp->GetString("application.video_cap_dir", true);
				video_app_path = CfgApp->GetString("application.video_exe_path", true);
				video_exe = CfgApp->GetString("application.video_exe", true);
				video_cmd_line = CfgApp->GetString("application.video_cmd_line", true);
				//std::string video_app = "C:\\Program Files\\obs - studio\\bin\\64bit";
				
				vid_proc.Start(video_exe, video_app_path, video_cap_dir, video_cmd_line);

				
			}

		}
		
		bool show_cell_boundary_cube	= CfgApp->GetBool("application.show_cell_boundary_cube", true);
		bool show_wall_as_boundary_cube = CfgApp->GetBool("application.show_wall_as_boundary_cube", true);
		bool particle_as_spheres		= CfgApp->GetBool("application.particle_as_spheres", true);
		bool show_boundary_as_obj		= CfgApp->GetBool("application.boundary_as_obj", true);
		bool is_lighting_app			= false;
		if (CfgApp->CheckKey("application.use_lighting"))
		{
			is_lighting_app = CfgApp->GetBool("application.use_lighting", true);
		}
		if (is_lighting_app == true)
		{
			if (ParticleLighting(pf, nullptr, nullptr, false))
			{
				ret = 1;
			}

		}
		// If this has both a boundary and spheres.
		//if (particle_as_spheres == true && (show_cell_boundary_cube == true || show_wall_as_boundary_cube ==true))
		else if (show_cell_boundary_cube == true || show_wall_as_boundary_cube == true || show_boundary_as_obj == true	|| particle_as_spheres == true)
		{
			
			if (ParticleBoundaryandSphere(pf, nullptr, nullptr, false))
			{
				ret = 1;
			}
		}
		// If this has a boundary and no spheres.
		/*else if ((show_cell_boundary_cube == true || show_wall_as_boundary_cube == true || show_boundary_as_obj == true) 
			&& particle_as_spheres == false)
		{
			if (ParticleBoundaryOnly(pf, nullptr, nullptr, false))
			{
				ret = 1;
			}

		}*/
		// No boudary and no spheres
		else
		{
			if (ParticleOnly(pf, nullptr, nullptr, false))
			{
				ret = 1;
			}
		}
	}
	if (video_cap == true)
		vid_proc.Terminate(0);

	return ret;
}
	

// Gloabl catch
catch (const std::exception& e)
{

	mout << "EXITING| TYPE:" << typeid(e).name() << " MSG:" << e.what() << ende;
	
	exit(1);
}


// New command-line values are strings unless a setting already defines the type.
static config_setting_t* AddCommandLineSetting(config_t& cfg, const std::string& key)
{
	auto* parent = config_root_setting(&cfg);
	size_t start = 0;
	while (true)
	{
		const auto dot = key.find('.', start);
		const auto name = key.substr(start, dot - start);
		if (name.empty())
			return nullptr;
		if (dot == std::string::npos)
			return config_setting_add(parent, name.c_str(), CONFIG_TYPE_STRING);

		auto* group = config_setting_get_member(parent, name.c_str());
		if (!group)
			group = config_setting_add(parent, name.c_str(), CONFIG_TYPE_GROUP);
		if (!group || config_setting_type(group) != CONFIG_TYPE_GROUP)
			return nullptr;
		parent = group;
		start = dot + 1;
	}
}

int ParseCommandLine(int argc, const char* argv[], ConfigObj* cfg_file)
{
	int ret = 1;
	mout << "Size of argc:" << argc << ende;
#if 1
	for (int ii = 0; ii < argc; ii++)
	{
		mout << "arg:" << ii << " is :" << argv[ii] << ende;

	}
#endif
	if (argc <= 1 || (argc - 1) % 2 != 0)
	{
		mout << "Expected key-value pairs, e.g. studyFile Particle.cfg" << ende;
		return 1;
	}
	for (int ii = 1; ii < argc; ii += 2)
	{
		const std::string key = argv[ii];
		const std::string value = argv[ii + 1];
		mout << "Processed key:" << key.c_str() << " at " << ii << ende;
		
		auto* setting = config_lookup(&cfg_file->m_cfg, key.c_str());
		if (!setting)
			setting = AddCommandLineSetting(cfg_file->m_cfg, key);
		if (!setting)
		{
			mout << "Could not add setting for :" << key.c_str() << ende;
			return 1;
		}
		float fval = 0.0;
		bool bval = true;
		int new_int = 0;
		switch (config_setting_type(setting))
		{
			case CONFIG_TYPE_INT:
				new_int = std::stoi(value,nullptr);
				ret = config_setting_set_int(setting, new_int);
				break;
			case CONFIG_TYPE_FLOAT:
				fval = std::stof(value);
				ret = config_setting_set_float(setting, fval);
				break;
			case CONFIG_TYPE_STRING:
				ret = config_setting_set_string(setting, value.c_str());
				break;
			case CONFIG_TYPE_BOOL:
				if (!value.compare("true"))
					bval = true;
				else if (!value.compare("false"))
					bval = false;
				else
				{
					mout << "Could not find bool type for :" << key.c_str() << ende;
					return 4;
				}
				ret = config_setting_set_bool(setting, bval);
				break;
			default:
			{
				mout << "Could not find key type for :" << key.c_str() << ende;
				return 1;
			}
		};
		if (ret == 0)
			return 3;
	}

	return 0;
}
