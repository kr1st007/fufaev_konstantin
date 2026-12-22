def task2():
    from datetime import time

    first = time.fromisoformat(input())
    second = time.fromisoformat(input())

    first_seconds = first.hour * 3600 + first.minute * 60 + first.second
    second_seconds = second.hour * 3600 + second.minute * 60 + second.second
    difference = second_seconds - first_seconds
    print(difference)


task2()
