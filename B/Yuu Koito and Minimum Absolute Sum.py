t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    a1 = a[:]

    if a1[0] == -1 and a1[-1] == -1:
        for i in range(n):
            if a1[i] == -1:
                a1[i] = 0
        print(0)
        print(*a1)

    elif (a1[0] == -1) != (a1[-1] == -1):
        if a1[0] == -1:
            a1[0] = a1[-1]
        else:
            a1[-1] = a1[0]

        for i in range(n):
            if a1[i] == -1:
                a1[i] = 0

        print(0)
        print(*a1)

    else:
        for i in range(n):
            if a1[i] == -1:
                a1[i] = 0

        print(abs(a1[-1] - a1[0]))
        print(*a1)
