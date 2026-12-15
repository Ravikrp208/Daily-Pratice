def frequency(lst):
    d = {}

    for x in lst:
        d[x] = d.get(x, 0) + 1

    return d

print(frequency([1, 2, 2, 3, 3, 3]))
