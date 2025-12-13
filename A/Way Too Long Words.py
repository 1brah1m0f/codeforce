n = int(input())
for i in range(n):
    a = input()
    if len(a) >=10:
        print("{}{}{}".format(a[0], (len(a)-2), a[-1]))
    else:
        print(a)