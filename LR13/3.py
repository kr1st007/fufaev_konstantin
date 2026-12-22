def task3():
    import datetime

    text = input()
    try:
        day = datetime.date.fromisoformat(text)
        if day.isoformat() == text:
            print("Да")
        else:
            print("Нет")
    except ValueError:
        print("Нет")


task3()
