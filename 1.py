input_line = input("введите числа через пробел: ")
e = input_line.split()
i = int(input("введите степень: "))
res = []

for el in e:
    if el.lstrip('-').isdigit():
        num = int(el)
        r = num ** i
        res.append(r)
    else:
        r = el * i
        res.append(r)

print("вывод:", *res)
