# Size-optimized Godot 4.7 web export template for FallingAsleep (2D, Compatibility renderer).
# Copy this file to the root of the Godot 4.7-stable source tree, then run: scons
# Output: bin/godot.web.template_release.wasm32.nothreads.zip

platform = "web"
target = "template_release"
threads = "no"               # matches variant/thread_support=false in export_presets.cfg

# Compiler size options
optimize = "size_extra"
lto = "full"
debug_symbols = "no"
deprecated = "no"            # drops compatibility code for removed APIs

# Engine features this 2D game doesn't use
disable_3d = "yes"
disable_physics_3d = "yes"
disable_navigation_3d = "yes"
disable_xr = "yes"
# disable_physics_2d = "yes"     # uncomment if you never use bodies/areas/raycasts
# disable_navigation_2d = "yes"  # uncomment if you never use NavigationAgent2D/regions
# disable_advanced_gui = "yes"   # removes RichTextLabel, Tree, GraphEdit, color picker, etc.
# build_profile = "../falling-asleep/profile.gdbuild"  # from Project > Tools > Engine Compilation Configuration

# Simpler text server: no ligatures / complex scripts (Arabic, Hindi...); fine for Latin text
module_text_server_adv_enabled = "no"
module_text_server_fb_enabled = "yes"

# Modules not needed (3D, XR, networking, video, runtime image/model loaders)
module_jolt_physics_enabled = "no"
module_godot_physics_3d_enabled = "no"
module_navigation_3d_enabled = "no"
module_csg_enabled = "no"
module_gridmap_enabled = "no"
module_gltf_enabled = "no"
module_fbx_enabled = "no"
module_meshoptimizer_enabled = "no"
module_raycast_enabled = "no"
module_openxr_enabled = "no"
module_webxr_enabled = "no"
module_mobile_vr_enabled = "no"
module_camera_enabled = "no"
module_basis_universal_enabled = "no"
module_ktx_enabled = "no"
module_dds_enabled = "no"
module_tga_enabled = "no"
module_hdr_enabled = "no"
module_bmp_enabled = "no"
module_theora_enabled = "no"     # Ogg Theora video
module_enet_enabled = "no"
module_multiplayer_enabled = "no"
module_webrtc_enabled = "no"
module_websocket_enabled = "no"
module_upnp_enabled = "no"
module_jsonrpc_enabled = "no"
module_msdfgen_enabled = "no"    # only needed for MSDF fonts
module_zip_enabled = "no"        # ZIPReader/ZIPPacker
minizip = "no"
brotli = "no"                    # only needed for WOFF2 fonts
# Kept on purpose: gdscript, godot_physics_2d, navigation_2d, ogg, vorbis, mp3, webp, jpg, svg,
# freetype, regex, noise, interactive_music, mbedtls (HTTPS/crypto).
