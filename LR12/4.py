def task4():
    import csv
    import json
    with open("LR12/data-60788-16-12-2026.csv", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")
        data = list(reader)
    with open("LR12/data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    with open("LR12/data.json", encoding="utf-8") as file:
        data = json.load(file)
    with open("LR12/new_data.csv", "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys(), delimiter=";")
        writer.writeheader()
        writer.writerows(data)
task4()
