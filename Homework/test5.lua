local Task = {}
Task.__index = Task

function Task:new(title)
    local obj = { title = title, done = false }
    return setmetatable(obj, self)
end

function Task:complete()
    self.done = true
end

local task = Task:new("Lua")
print(task.title, task.done)

task:complete()
print(task.title, task.done)
