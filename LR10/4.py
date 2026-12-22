def task4():
    import numpy as np
    a = float(input())
    b = float(input())
    N = int(input())
    M = int(input())
    array = np.random.uniform(a, b+1, (N, M))
    print(array)
    array1=array - array.mean(axis=1, keepdims=True)
    
    print("4.1.", array1)
    i = int(input())
    j = int(input())
    array2 = array
    array2[[i, j]] = array2[[j, i]]
    print("4.2",array2)

    array3 = array
    array3 = array3.reshape(M, N)
    print("4.3.", array3)
    array4 = array

    array4 = array4.ravel()
    print("4.4.", array4)
task4()
