local sum = 0

for i = 1, 10 do
    if i % 2 == 0 then
        print("Четное:", i)
        sum = sum + i
    end
end

print("Сумма:", sum)
