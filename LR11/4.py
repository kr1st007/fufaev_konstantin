def task4():
    import re
    text = input()
    times = re.findall(r"(?<![\d:])(?:[01][0-9]|2[0-3]):[0-5][0-9](?![\d:])", text)
    print(times)
task4()