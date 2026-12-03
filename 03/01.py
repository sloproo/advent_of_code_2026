with open("input.txt") as f:
    puut = []
    y = 0
    for r in f:
        for x in range(len(r.strip())):
            if r[x] == "#":
                puut.append((x, y))
        y += 1
    korkeus = y
    leveys = max(puu[0] for puu in puut) + 1

print(puut)
print(leveys)
print(korkeus)