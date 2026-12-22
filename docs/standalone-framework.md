# Standalone campaign architecture
The campaign manifest is authoring metadata, not an engine configuration.
The bootstrap module must be wired to a verified new-game callback. Register both pod_info and pod_campaign_info in the original info portion list.
Actor identity, spawn binding, NPC profiles, dialogue registration, original quest suppression and main menu remain pending. Do not disable original scripts indiscriminately: shared A-Life and initialization logic must remain functional.
GOG and Steam classic 1.6.02 are intended targets; Enhanced Edition is not currently a target. The read-only preflight is not an installer and does not verify game version.
Use a separate test installation. No original assets are distributed.
