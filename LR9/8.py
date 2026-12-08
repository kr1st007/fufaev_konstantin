def task8():
    d = {}
    while True:
        s = input()
        if s == "":
            break
        if ":" in s:
            region, cities = s.split(":")
            for city in cities.split(","):
                d[city.strip()] = region
        else:
            print(d[s])
task8()
