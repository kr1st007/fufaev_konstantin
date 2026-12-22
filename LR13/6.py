def task6():
    from datetime import date
    first = date.fromisoformat(input())
    second = date.fromisoformat(input())
    if first < second:
        print("Первая")
    elif first > second:
        print("Вторая")
    else:
        print("Равны")

task6()
