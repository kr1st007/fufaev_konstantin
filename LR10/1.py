def task1():
    import numpy as np
    a = np.zeros(10)
    a[5] = 1
    print("1.1:", a)
    print("1.2:", np.arange(15))
    print("1.3:", np.linspace(3, 10, 12))
    print("1.4:", np.full(8, 3.2))
    print("1.5:", np.random.uniform(12, 43, 10))
task1()
