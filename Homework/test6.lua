local co = coroutine.create(function()
    for i = 1, 3 do
        coroutine.yield(i)
    end
    return "Done"
end)

for i = 1, 4 do
    local ok, value = coroutine.resume(co)
    print(ok, value)
end

print(coroutine.status(co))
