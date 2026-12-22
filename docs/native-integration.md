# Native integration
The actor adapter uses has_info and give_info_portion, exported by OpenXRay in src/xrGame/script_game_object_script3.cpp.
Register pod_info.xml in the original game's info_portions file list before calling the adapter. Do not replace the original system.ltx.
The adapter reconstructs quest state from actor info portions; actual save/load behavior requires an engine test.
Remaining: inspect original unpacked configs, register dialogue and task, select a verified spawn point, configure actor identity, validate Russian string encoding, run in OpenXRay.
No original game files are redistributed. This is not yet a playable mod.
