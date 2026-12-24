def task():
    import argparse

    parser = argparse.ArgumentParser(description="Работа с текстовыми файлами")
    parser.add_argument("text", nargs="?", help="Текст для записи")
    parser.add_argument("-f", "--file", default="LR14/Task1_output.txt",help="Имя файла")
    parser.add_argument("-r", "--read", action="store_true",help="Чтение файла")
    parser.add_argument("-c", "--count", action="store_true",help="Подсчёт слов и строк")
    args = parser.parse_args()
    if args.read or args.count:
        try:
            with open(args.file, "r", encoding="utf-8") as file:
                text = file.read()
            if args.read:
                print(text)
            if args.count:
                print("Количество слов:", len(text.split()))
                print("Количество строк:", len(text.splitlines()))
        except FileNotFoundError:
            print("Ошибка: файл не найден")
    elif args.text is None:
        parser.error("Необходимо передать текст")
    else:
        with open(args.file, "w", encoding="utf-8") as file:
            file.write(args.text)
        print("Текст успешно записан")
task()
