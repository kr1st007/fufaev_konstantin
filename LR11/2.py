def task2():
    import re
    text = input()
    colors = re.findall(r"#[0-9a-fA-F]{6}", text)
    print(colors)
task2()
