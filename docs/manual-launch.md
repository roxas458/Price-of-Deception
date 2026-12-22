# Manual integration checklist
1. Install a compatible OpenXRay build and legally owned Call of Pripyat 1.6.02 assets in a separate test directory.
2. Unpack the original configs for inspection. Keep backups.
3. Register pod_info.xml in the original info portion list and pod_strings.xml in the active string table configuration as required by the build.
4. Identify original actor profile, spawn data and a suitable dialogue NPC. Do not guess spawn vertex IDs.
5. Wire dialogue actions to pod_quest.accept, found and finish using verified actor argument conventions.
6. Verify task API signatures, localization, new game spawn and save/load.
7. Test both dialogue branches and check the engine log.
Current repository is not a ready-to-launch distribution. No original configs or spawn files have been modified.
