def task1():
    import json
    with open("LR12/users.json", "r", encoding="utf-8") as file:
        users = json.load(file)
    for user in users:
        print(f"имя {user["name"]}")
        print(f"город {user["address"]["city"]}")
        print(f"номер телефона {user["phone"]}")
        print("-"*30)
task1()
