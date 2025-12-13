t = int(input())
for _ in range(t):
    n = int(input())
    count = 0
    for w in range(n // 4 + 1):  # inək sayı
        remaining = n - 4*w
        if remaining % 2 == 0:   # qalan ayaqların toyuq sayı ilə bölünməsi
            count += 1
    print(count)
