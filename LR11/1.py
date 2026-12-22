def task1():
    import re
    text = input()
    print(re.sub(r"1", "один", text))
task1()