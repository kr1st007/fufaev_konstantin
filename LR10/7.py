def task7():
    import numpy as np 
    a = float(input())
    b = float(input())
    n = int(input())
    array = np.random.uniform(a, b, n)
    k = int(input())
    print(np.sort(array)[::-1][:k])
task7()