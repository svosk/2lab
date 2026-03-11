i = {1: 11, 2: 22, 3: 33, 4: 4, 5: 33, 6: 1}

key = set(i)
value = set(i.values())

print("множество ключей:", key)
print("множество значений:", value)

union = key | value

print("объединение множеств:", union)
