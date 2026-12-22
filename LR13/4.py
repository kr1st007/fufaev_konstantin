def task4():
    from datetime import date
    day = date.fromisoformat(input())
    days = int(input())
    print(date.fromordinal(day.toordinal() + days))
task4()
