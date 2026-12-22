def task5():
    import numpy as np
    a = int(input())
    b = int(input())
    n = int(input())

    array = np.random.randint(a, b+1, n)
    print(array)
    print("5.1", array[(array > 4) & (array % 3 == 0)])

    changed = array.copy()
    changed[(changed >= 4) & (changed <= 7)] *= -1
    print("5.2.", changed)

    second = np.random.randint(a, b+1, n)
    print("5.3.", second)
    print(np.count_nonzero(array == second))
task5()