def line_search(A:list,x:int,k = 0):
    for i in range(k, len(A)):
        if A[i] == x:
            return i
    return -1
def bin_seacrh(array,element):
    mid = 0
    start = 0
    end = len(array)-1
    step = 0
    while (start <= end):
        mid = (start + end) // 2
        step = step+1
        if element == array[mid]:
            return mid
        if element < array[mid]:
            end = mid - 1
        else:
            start = mid + 1
    return -1
def selectionSort(A):
    for i in range(len(A) - 1):
        nmin = i
        for j in range(i + 1, len(A)):
            if A[j] < A[nmin]:
                nmin = j
        A[i], A[nmin] = A[nmin], A[i]
        print(A)
import random
def QuickSort(A, l, r):
    if l >= r:
        return
    else:
        q = random.choice(A[l:r + 1])
        i = l
        j = r
        while i <= j:
            while A[i] < q:
                i += 1
            while A[j] > q:
                j -= 1
            if i <= j:
                A[i], A[j] = A[j], A[i]
                i += 1
                j -= 1
                QuickSort(A, l, j)
                QuickSort(A, i, r)