
def zd31(lst):
    max = 0
    for i in range(len(lst)):
        if lst[i] > lst[max]:
            max = i
    res = 0
    for i in range(max + 1,len(lst)):
        res += lst[i]
    return res

def zd32(lst):
    cnt = 0
    for i in range(len(lst) - 1,-1,-1):
        if lst[i] < 0:
            cnt += 1
            if cnt ==2:
                res = 1
                for v in range(i + 1,len(lst)):
                    res *= lst[v]
    return res
