c = int(input())
def zd2(lst,c):
    less = len([i for i in lst if i < c])
    summ = sum([abs(i) for i in lst])
    return less,summ
