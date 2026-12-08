def task7():
    d = {}
    while True:
        s = input()
        if s == "":
            break
        name, product, count, price = s.split()
        count = int(count)
        price = int(price)
        if name not in d:
            d[name] = {"products": {}, "total": 0}
        products = d[name]["products"]
        products[product] = products.get(product, 0) + count
        d[name]["total"] += count * price
    for name in d:
        print(name + ":")

        for product, count in d[name]["products"].items():
            print(product, count)

        print("Расходы:", d[name]["total"])
        print()
task7()
