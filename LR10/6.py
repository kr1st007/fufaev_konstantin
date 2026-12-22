def task6():
    import numpy as np
    a = float(input())
    b = float(input())
    n = int(input())
    array = np.random.uniform(a, b, n)
    number = float(input())
    diff = np.abs(array - number)
    mask = np.isclose(diff,np.min(diff))
    print(array)
    print(array[mask][0])
task6()