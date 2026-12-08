def task5():
    students = set(input().split())
    workers = set(input().split())
    
    print("Все люди:",students | workers)

    print("Одновременно и учатся, и работают:",students & workers)

    print("только учатся:",students - workers)

    print("только учатся, либо только работают:",students ^ workers)
    
task5()
