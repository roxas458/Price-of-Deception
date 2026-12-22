# Runtime integration
Menu JSON is authoring metadata, not an X-Ray UI file.
New game must use a verified engine callback and spawn data. The campaign bootstrap cannot replace the stock new-game handler yet.
Stage an isolated overlay with python tools/install_overlay.py <new-directory>.
The staging tool does not modify GOG or Steam installations and does not create a runnable game.
Before release: bind menu XML and callbacks, register both info files, verify actor profile and spawn, isolate original quest triggers while retaining shared simulation scripts, and test new game/save/load.
