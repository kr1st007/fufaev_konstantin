c = int(input())
def zd11(lst,c):
    cnt = 0
    for i in lst:
        if i < c:
            cnt += 1
    return cnt
def zd12(lst):
    res = 0
    for i in lst:
        res += abs(i)
    return res
def zd13(lst):
    res = 1
    for i in range(0,len(lst),2):
        res *= lst[i]
    return res