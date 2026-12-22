local env = {}
setmetatable(env, {__index = _G})
env.pod_campaign = {
    initialize = function(actor) actor.active = true; return true end,
    current_chapter = function() return "chapter_01" end
}
local chunk = assert(loadfile("gamedata/scripts/pod_runtime.script"))
setfenv(chunk, env)
chunk()
local actor = {active = false}
function actor:has_info(id) return id == "pod_campaign_initialized" and self.active end
assert(not env.on_actor_ready(nil))
assert(not env.campaign_active(actor))
assert(env.chapter(actor) == nil)
assert(env.on_actor_ready(actor))
assert(env.campaign_active(actor))
assert(env.chapter(actor) == "chapter_01")
print("Runtime mock tests passed")
