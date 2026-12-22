# OpenXRay runtime map
Pinned revision: 2a8e51405682f9aae63c184a8174b6862ef8ef5d.
Verified source: res/gamedata/scripts/ui_main_menu.script.
The menu uses CScriptXmlInit, ui_mm_main.xml, background, shniaga_wnd and static_version. Stock new-game command: start server(all/single/alife/new) client(localhost).
This command starts stock ALife spawn data, not a custom campaign. Do not expose it as a finished Price of Deception new game until spawn and actor bindings are verified.
Preserve existing menu controls and patch only the title after inspecting the actual UI XML. Keep shared simulation and actor callbacks.
