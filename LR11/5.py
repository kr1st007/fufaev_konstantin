def task5():
    import re
    n = int(input("Количество произведений: "))
    books = [input() for i in range(n)]
    pattern = r"^\s*([А-ЯЁа-яё])[А-ЯЁа-яё-]*\s+([А-ЯЁа-яё])[А-ЯЁа-яё-]*\s+([А-ЯЁа-яё-]+)\.\s*(.+)"
    for book in books:
        print(re.sub(pattern, r"\3, \1. \2. \4", book))
task5()
