def task3():
    import csv
    total = 0
    with open("LR12/numbers.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            result = sum(map(int, row))
            total += result
    print(total)
task3()
