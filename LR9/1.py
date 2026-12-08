def zd1(n:str):
    n = n.lower()
    res = []
    for i in n:
        if i not in res:
            res.append(i)
    print("".join(res))
    print(len(res))
zd1(str(input()))