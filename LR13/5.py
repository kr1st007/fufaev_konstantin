def task5():
    from datetime import datetime
    value = datetime.fromisoformat(input())
    print(f"{value.day:02d}.{value.month:02d}.{value.year:04d} ",f"{value.hour:02d}:{value.minute:02d}")
task5()
