def task8():
    import numpy as np
    a = float(input())
    b = float(input())
    N = int(input())
    M = int(input())
    first = np.random.uniform(a, b, (N, M))
    second = np.random.uniform(a, b, (M, N))
    print(first @ second)
    first_square = np.random.uniform(a, b, (N, N))
    second_square = np.random.uniform(a, b, (N, N))
    result = first_square @ second_square

    print(np.diag(result))
task8()