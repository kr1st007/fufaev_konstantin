def task3():   
    import re
    text = input()
    words = re.findall(r"\b[аеёиоуыэюяaeiou][а-яёa-z]*\b", text, re.IGNORECASE)
    print(words)
task3()