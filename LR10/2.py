def task2():
    import numpy as np
    print(np.random.randint(0, 100, (12, 12)))
    print(np.random.random((3, 3, 2)))
    a = np.zeros((5, 5))
    a[1:-1, 1:-1] = 1
    print(a)
    print(np.diag([1, 2, 3, 4], k=1))
    print(np.tile([[1, 0], [0, 1]], (4, 4)))
task2()