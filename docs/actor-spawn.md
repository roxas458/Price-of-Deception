# Actor and spawn integration
Pinned OpenXRay source: src/xrServerEntities/xrServer_Objects_ALife_Monsters_script.cpp exports profile_name, set_profile_name, character_name and set_character_name for CSE_ALifeTraderAbstract.
The new adapter requires a verified server actor object and an existing registered profile. It does not discover the actor, register a profile or alter spawn data.
ALife spawn registry: src/xrGame/alife_spawn_registry.cpp and .h. A valid start requires original level/game graph data and a compatible spawn file.
Target: Skadovsk, Zaton. Do not invent coordinates or vertex IDs. Inspect the installed classic game's spawn data before creating a replacement.
Verify actor inheritance, profile registration, encoding, lifecycle callback, NPC placement, and save/load in engine. No Windows build has been produced.
