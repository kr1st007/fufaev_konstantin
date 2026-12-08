def zd3():
    players = []
    for i in range(5):
        name,height = input().split()
        players.append((int(height),name))
    players.sort()
    for height,name in players:
        print(height,"-",name)
zd3()
