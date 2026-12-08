
def zd6(lst):
    left =0
    right = len(lst) - 1
    while left < right:
        while left < right and lst[left] > 0:
            left += 1
        while left < right and lst[right] <= 0:
            right -= 1
        if left < right:
            lst[left],lst[right] = lst[right],lst[left] 
            left += 1
            right -= 1
    return lst
