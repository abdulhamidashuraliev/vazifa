lst = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]

result = []

for t in lst:
    result.append(t[:-1] + (100,))

print(result)