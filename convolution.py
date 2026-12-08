x = {0: 0.5, 1: 2}
h = {0: 1, 1: 1, 2: 1}

for n in range(-2, 6):
    y = 0
    for k in x:
        y += x[k] * h.get(n - k, 0)
    print(f"y[{n}] = {y}")
