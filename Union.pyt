a = [1, 2, 3, 2, 1]
b = [3, 2, 2, 3, 3, 2]

union_set = set()

for x in a:
    union_set.add(x)

for x in b:
    union_set.add(x)

print(list(union_set))
