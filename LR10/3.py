def task3():
    import numpy as np
    a = float(input())
    b = float(input())
    n = int(input())
    array = np.random.uniform(a, b+1, n)
    print(array.max())
    print(array.min())
    array[array.argmax()] = -1
    print(array)
    array = np.sort(array)[::-1]
    print(array)
task3()