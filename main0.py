g, c, l = map(int,input().split())
if min(g, c, l) >= 80 and max(g, c, l) <= 100:
    if max(g, c, l) - min(g, c, l) >=10:
        print("check again")
    else:
        a = sorted(list([g, c, l]))
        print("Final {}".format(a[1]))