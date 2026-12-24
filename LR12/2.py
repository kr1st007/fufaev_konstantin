def task2():
    import csv
    def way1():
        with open("LR12/data-60788-16-12-2026.csv", encoding="utf-8-sig") as file:
            reader = csv.reader(file, delimiter=";")
            headers = next(reader)
            for row in reader:
                for i in range(len(row)):
                    print(headers[i], ":", row[i])
                print("-" * 40)
    def way2():
        with open("LR12/data-60788-16-12-2026.csv", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file, delimiter=";")
            for row in reader:
                for key, value in row.items():
                    print(key, ":", value)
                print("-" * 40)
    way1()  
    way2()
task2()
