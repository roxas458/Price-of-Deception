local story = dofile("gamedata/scripts/pod_story.script")
for _, choice in ipairs({"truth", "conceal"}) do
    local s = story.new()
    assert(not story.advance(s, "found"))
    assert(story.advance(s, "accept"))
    assert(story.advance(s, "found"))
    assert(story.advance(s, choice))
    assert(s.stage == "complete")
    assert(s.choice == choice)
    assert(s.trust == (choice == "truth" and 1 or -1))
    assert(not story.advance(s, choice))
end
print("Story tests passed")
