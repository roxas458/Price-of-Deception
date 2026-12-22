local env = {}
setmetatable(env, {__index = _G})
local chunk = assert(loadfile("gamedata/scripts/pod_native.script"))
setfenv(chunk, env)
chunk()
for _, choice in ipairs({"truth", "conceal"}) do
    local actor = { flags = {} }
    function actor:has_info(id) return self.flags[id] == true end
    function actor:give_info_portion(id) self.flags[id] = true end
    assert(not env.advance(actor, "found"))
    assert(env.advance(actor, "accept"))
    assert(env.advance(actor, "found"))
    assert(env.advance(actor, choice))
    local stage, trust = env.state(actor)
    assert(stage == "complete")
    assert(trust == (choice == "truth" and 1 or -1))
    assert(not env.advance(actor, "truth"))
end
print("Native adapter mock tests passed")
