local env = {}
setmetatable(env, {__index = _G})
local chunk = assert(loadfile("gamedata/scripts/pod_actor.script"))
setfenv(chunk, env)
chunk()
local actor = {}
function actor:set_profile_name(value) self.profile = value end
function actor:profile_name() return self.profile end
function actor:set_character_name(value) self.name = value end
function actor:character_name() return self.name end
assert(not env.apply_identity(nil, "pod_actor", "Snag"))
assert(not env.apply_identity(actor, "", "Snag"))
assert(env.apply_identity(actor, "pod_actor", "Snag"))
assert(actor.profile == "pod_actor")
assert(actor.name == "Snag")
print("Actor adapter mock tests passed")
