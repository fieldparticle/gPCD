// ============================================================================
// LightingBall: Cathedral Lighting
// ============================================================================

scene_model = {
  objects = (
    {
      name 				= "lighting_sphere";
      enabled 			= true;
      render_enabled 	= false;
      type 				= "sphere";
      center 			= [20.0, 20.0, 20.0];
      radius 			= 4.0;
      material_id 		= 1;
      surface_id 		= 1000;
      initial_surface_color = [0.0, 0.0, 0.0, 1.0];
      sphere_lat_segments = 64;
      sphere_lon_segments = 128;
      roles 			= ["collision", "boundary_markers", "lighting_surface"];
	  obj_file = "J:/gPCD/vulkan/sim/LightingBall/UFBall.obj";
	  mesh_file = "J:/gPCD/vulkan/sim/LightingBall/UFBall.mesh.cfg";
      obj_regions = (
        {
          obj_name = "UF_F";
          material_id = 7;
        },
        {
          obj_name = "UF_U";
          material_id = 7;
        }
      );
    },
    {
      name 					= "shadow_wall";
      enabled 				= true;
      render_enabled 		= false;
      type 					= "rectangle";
      origin 				= [27.0, 14.0, 14.0];
      u_axis 				= "y";
      u_length 				= 14.0;
      v_axis 				= "z";
      v_length 				= 14.0;
      normal 				= [-1.0, 0.0, 0.0];
      material_id 			= 2;
      surface_id 			= 2000;
      initial_surface_color 	= [0.0, 0.0, 0.0, 1.0];
      deposit_radius 		= 0.65;
      roles 				= ["collision", "boundary_markers", "lighting_surface"];
      rectangle_u_segments 	= 80;
      rectangle_v_segments 	= 80;
    },
    {
      name 					= "reflecting_wall";
      enabled 				= true;
      render_enabled 		= false;
      type 					= "rectangle";
      origin 				= [13.0, 14.0, 5.0];
      u_axis 				= "x";
      u_length 				= 14.0;
      v_axis 				= "y";
      v_length 				= 14.0;
      normal 				= [0.0, 0.0, 1.0];
      material_id 			= 3;
      surface_id 			= 3000;
      initial_surface_color = [0.0, 0.0, 0.0, 1.0];
	  deposit_radius 		= 0.5;
      roles 				= ["collision", "boundary_markers", "lighting_surface"];
      rectangle_u_segments 	= 10;
      rectangle_v_segments 	= 10;
    }
  );

};

reflecting_wall_light_map = {
  enabled = true;
  surface_id = 3000;
  width = 64;
  height = 64;
  splat_radius = 10.0;
  splat_alpha = 0.06;
  glass_tint = [0.08, 0.12, 0.14, 0.35];
  reflection_gain = 1.5;
  fresnel_strength = 0.25;
};

sphere_decal_bucket_search_radius = 2;

// --------------------------------------------------------------------------
// Domain and view
// --------------------------------------------------------------------------
x_axis_lims 				= [0.0, 40.0];
y_axis_lims 				= [0.0, 40.0];
z_axis_lims 				= [0.0, 42.0];

cell_array_width 			= 40;
cell_array_height 			= 40;
cell_array_depth 			= 40;
// Mobile particles die/recycle before they can drift outside the legal scene.
death_bounds 				= [1, 38, 1, 38, 1, 38];
// Must be large enough for dense photons plus boundary markers in one cell.
cell_occupancy_list_size 	= 404;

// Debug particle point size only. Does not affect surface-light deposit size.
gl_point_size 				= 1.5;

// --------------------------------------------------------------------------
// Photon stream
// --------------------------------------------------------------------------
particle_streams = (
  {
    name 							= "photon_beam";
    enabled 						= true;
    material_id 					= 0;
    radius 							= 0.025;
    particle_separation_distance 	= 0.005;

    // Dense x-directed beam matched to the shadow_wall y/z face.
    // Vulkan profile is dense: 80 x 80 = 6400 photons per wave.
    initial_particle_velocity 		= [0.5, 0.0, 0.0];
	

    release_start_frame 			= 10;
    release_columns 				= 1;
    particles_per_wave 				= 25600;
    spacing_factor 					= 1.05;

    inlet_axis 						= "x";
    inlet_value 					= 15.0;

    span_u_axis 					= "y";
    span_u_min 						= 14.0;
    span_u_max 						= 28.0;
    span_u_count 					= 160;

    span_v_axis 					= "z";
    span_v_min 						= 14.0;
    span_v_max 						= 28.0;
    span_v_count 					= 160;
  },
  {
    name 							= "diffuse_beam_sphere";
    enabled 						= true;
    material_id 					= 6;
    radius 							= 0.015;
    particle_separation_distance 	= 0.005;
	relative_mass 					= 0.025;
    // Dense x-directed beam matched to the shadow_wall y/z face.
    // Vulkan profile is dense: 80 x 80 = 6400 photons per wave.
    initial_particle_velocity 		= [-0.5, 0.0, 0.0];

    release_start_frame 			= 10;
    release_columns 				= 1;
    particles_per_wave 				= 8100;
    spacing_factor 					= 1.05;

    inlet_axis 						= "x";
    inlet_value 					= 24.5;

    span_u_axis 					= "y";
    span_u_min 						= 14.0;
    span_u_max 						= 28.0;
    span_u_count 					= 90;

    span_v_axis 					= "z";
    span_v_min 						= 14.0;
    span_v_max 						= 28.0;
    span_v_count 					= 90;
  },
  {
    name 							= "diffuse_beam_wall";
    enabled 						= true;
    material_id 					= 4;
    radius 							= 0.025;
    particle_separation_distance 	= 0.005;
	relative_mass 					= 0.25;
    // Dense x-directed beam matched to the shadow_wall y/z face.
    // Vulkan profile is dense: 80 x 80 = 6400 photons per wave.
    initial_particle_velocity 		= [0.5, 0.0, 0.0];

    release_start_frame 			= 10;
    release_columns 				= 1;
    particles_per_wave 				= 8100;
    spacing_factor 					= 1.05;

    inlet_axis 						= "x";
    inlet_value 					= 26.0;

    span_u_axis 					= "y";
    span_u_min 						= 14.0;
    span_u_max 						= 28.0;
    span_u_count 					= 90;

    span_v_axis 					= "z";
    span_v_min 						= 14.0;
    span_v_max 						= 28.0;
    span_v_count 					= 90;
  },
  {
    name 							= "reflection_beam";
    enabled 						= true;
    material_id 					= 5;
    radius 							= 0.025;
    particle_separation_distance 	= 0.005;
	relative_mass 					= 1.0;

    // Reflection test beam starts just above the reflecting_wall and moves
    // toward the sphere. Later it will carry sphere color back to the wall.
    initial_particle_velocity 		= [0.0, 0.0, 0.5];

    release_start_frame 			= 10;
    release_columns 				= 1;
    particles_per_wave 				= 25600;
    spacing_factor 					= 1.05;

    inlet_axis 						= "z";
    inlet_value 					= 6.0;

    span_u_axis 					= "x";
    span_u_min 						= 13.0;
    span_u_max 						= 27.0;
    span_u_count 					= 160;

    span_v_axis 					= "y";
    span_v_min 						= 14.0;
    span_v_max 						= 28.0;
    span_v_count 					= 160;
  },
  {
    name 							= "diffuse_environment";
    enabled 						= false;
    material_id 					= 4;
    radius 							= 0.025;
    particle_separation_distance 	= 0.005;
    relative_mass 					= 0.05;

    // Environment-sphere emitters use the magnitude of this velocity. The
    // per-particle direction is generated from the emitter direction mode.
    initial_particle_velocity 		= [0.5, 0.0, 0.0];

    release_start_frame 			= 16;
    release_columns 				= 1;
    particles_per_wave 				= 6400;
    spacing_factor 					= 1.05;

    emitter = {
      type 							= "environment_sphere";
      bounds 						= "death_bounds";
      radius_mode 					= "inscribed";
      bounds_margin 				= 1.0;
      point_count 					= 6400;
      direction_mode 				= "diffuse_toward_point";
      target 						= [20.0, 20.0, 20.0];
      angular_jitter_degrees 		= 10.0;
    };
  }
);

// --------------------------------------------------------------------------
// Integration
// --------------------------------------------------------------------------
dt 								= 0.00001;
// LIVE: material table. Particles default to material_id 0 unless explicitly tagged.
//
// Display fields:
//   color_mode/color affect particle/debug rendering.
//   debug_visible/debug_color affect debug visibility, not deposited light.
//
// Optical fields:
//   spectral_response/spectral_emission affect spectral deposit.
//   photon_coupling is the current brightness/strength transfer knob.
//   photon_surface_behavior chooses what a photon does when it hits material.
//   contact_illumination chooses how a new deposit replaces existing light:
//     current, max, min, or first.
material_properties = (
  {
    // Full-strength direct beam photons.
    material_id 			= 0;
    name 					= "beam photon";
    particle_type 			= "photon";
    relative_mass 			= 1.0;
    color_mode 				= "LUMENS";
    color 					= [0.5, 0.5, 1.0, 1.0];
    debug_visible 			= true;
    debug_color 			= [0.0, 0.0, 1.0, 1.0];
    spectral_response 		= [1.0, 1.0, 1.0];
    photon_surface_behavior = "NONE";
    contact_illumination 	= "max";
  },
  {
    // Orange sphere material. SURFACE_COLOR deposits orange light on
    // the analytic sphere surface and can reflect in the current model.
    material_id 				= 1;
    name 						= "sphere";
    particle_type 				= "regular";
    color_mode 					= "SOLID";
    color 						= [1.0, 0.18, 0.0, 1.0];
    debug_visible 				= true;
    debug_color 				= [0.0, 0.0, 0.0, 0.0];
    spectral_response 			= [1.0, 0.18, 0.0];
    spectral_emission 			= [1.0, 0.18, 0.0];
    photon_coupling 			= 1.0;
    photon_min_relative_mass 	= 0.1;
    photon_surface_behavior 	= "SURFACE_COLOR";
    contact_illumination 		= "max";
  },

  {
    // Absorbing shadow wall. ABSORB deposits grayscale light and kills the
    // photon. Brightness is controlled by photon_coupling, not color/debug_color.
    // For a darker wall, lower photon_coupling, for example 0.25.
    material_id 				= 2;
    name 						= "shadow_wall";
    particle_type 				= "regular";
    color_mode 					= "SOLID";
    color 						= [0.0, 0.0, 0.0, 1.0];
    debug_visible 				= true;
    debug_color 				= [0.0, 1.0, 0.0, 1.0];
    spectral_response 			= [1.0, 1.0, 1.0];
    spectral_emission 			= [1.0, 1.0, 1.0];
    // Head-on photons with coupling 1.0 can deposit white on this wall.
    photon_coupling 			= 0.05;
    photon_min_relative_mass 	= 0.001;
    photon_surface_behavior 	= "ABSORB";
    contact_illumination 		= "max";
  }
  ,
  {
    // Reflecting wall receiver. REFLECT accepts carried reflection-photon
    // payload and retires the courier photon.
    material_id 				= 3;
    name 						= "reflecting_wall";
    particle_type 				= "regular";
    color_mode 					= "SOLID";
    color 						= [0.0, 0.0, 0.0, 1.0];
    debug_visible 				= true;
    debug_color 				= [0.0, 1.0, 0.0, 1.0];
    spectral_response 			= [1.0, 1.0, 1.0];
    spectral_emission 			= [1.0, 1.0, 1.0];
    // Head-on photons with coupling 1.0 can deposit white on this wall.
    photon_coupling 			= 1.0;
    photon_min_relative_mass 	= 1.0;
    photon_surface_behavior 	= "REFLECT";
    contact_illumination 		= "max";
  },
  {
    // Lower-strength fill photons. Streams can still override relative_mass.
    material_id 				= 4;
    name 						= "diffuse photon";
    particle_type 				= "photon";
    relative_mass 				= 0.25;
    color_mode 					= "LUMENS";
    color 						= [0.5, 0.8, 1.0, 1.0];
    debug_visible 				= true;
    debug_color 				= [0.0, 1.0, 1.0, 1.0];
    spectral_response 			= [1.0, 1.0, 1.0];
    photon_surface_behavior 	= "NONE";
    contact_illumination 		= "max";
  },
  {
    // Reflection courier photons. They carry surface color in photon_payload.
    material_id 				= 5;
    name 						= "reflective photon";
    particle_type 				= "reflection_photon";
    relative_mass 				= 0.25;
    color_mode 					= "LUMENS";
    color 						= [1.0, 0.5, 1.0, 1.0];
    debug_visible 				= true;
    debug_color 				= [1.0, 0.0, 0.0, 1.0];
    spectral_response 			= [1.0, 1.0, 1.0];
    photon_surface_behavior 	= "NONE";
    contact_illumination 		= "max";
	photon_life_time 			= "perish";
  },
  {
    // Lower-strength fill photons. Streams can still override relative_mass.
    material_id 				= 6;
    name 						= "diffuse shpere photon";
    particle_type 				= "photon";
    relative_mass 				= 0.25;
    color_mode 					= "LUMENS";
    color 						= [0.5, 0.8, 1.0, 1.0];
    debug_visible 				= true;
    debug_color 				= [0.0, 1.0, 0.0, 1.0];
    spectral_response 			= [1.0, 1.0, 1.0];
    photon_surface_behavior 	= "NONE";
    contact_illumination 		= "max";
  },
  {
    // Yellow sphere material. SURFACE_COLOR deposits spectral yellow light on
    // the analytic sphere surface and can reflect in the current model.
    material_id 				= 7;
    name 						= "sphere text";
    particle_type 				= "regular";
    color_mode 					= "SOLID";
    color 						= [0.0, 0.0, 1.0, 1.0];
    debug_visible 				= false;
    debug_color 				= [0.0, 0.0, 0.0, 0.0];
    spectral_response 			= [1.0, 1.0, 0.0];
    spectral_emission 			= [1.0, 1.0, 0.0];
    photon_coupling 			= 1.0;
    photon_min_relative_mass 	= 0.001;
    photon_surface_behavior 	= "SURFACE_COLOR";
    contact_illumination 		= "max";
  }
);
// --------------------------------------------------------------------------
// Output
// --------------------------------------------------------------------------
study 				= false;
num_studies 		= 0;
output_file_prefix 	= "LightingBall_Vk";
