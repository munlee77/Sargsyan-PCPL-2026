local function apply(f, x)
    return f(x)
end

print("Square:", apply(function(x)
    return x * x
end, 5))

local function create_counter()
    local count = 0
    return function()
        count = count + 1
        return count
    end
end

local a = create_counter()
local b = create_counter()
print(a(), a(), b())
