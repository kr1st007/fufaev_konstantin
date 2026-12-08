import random
def zd41(lst):
    for i in range(len(lst)):
        if lst[i] == 0:
            lst[i] = random.randrange(-1,-100,-1)
    return lst
def zd42(lst):
    for i in range(len(lst)):
        if lst[i] != 0 and lst[i] % 2 ==0:
            lst[i] = 1/lst[i]
    return lst
