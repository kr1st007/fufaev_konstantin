def task6():
    stroka1 = input().lower().replace(" ", "")
    stroka2 = input().lower().replace(" ", "")
    d1 = {}
    d2 = {}
    for i in stroka1:
        d1[i] = d1.get(i,0)+1
    for i in stroka2:
        d2[i] = d2.get(i,0) + 1
    print(d1 == d2)
task6()
