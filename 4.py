t = input("Введите строку: ")
wd = t.split()
count_dict = {}

for w in wd:
    low_w = w.lower()

    if low_w in count_dict:
        count_dict[low_w] += 1
    else:
        count_dict[low_w] = 1

for w, c in count_dict.items():
    print(f"{w}: {c}")
