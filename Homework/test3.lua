local tasks = {
    { title = "Physics", done = true },
    { title = "Math", done = false }
}

table.insert(tasks, { title = "Lua", done = false })

for i, task in ipairs(tasks) do
    print(i, task.title, task.done)
end

local count = 0
for key, value in pairs(tasks[1]) do
    count = count + 1
end
print("Fields:", count)
