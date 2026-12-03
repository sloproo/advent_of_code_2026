import itertools

with open("input.txt") as f:
    puut = []
    ruudukko = []
    y = 0
    puut_riveissä = {}
    for r in f:
        ruudukko.append([c for c in r.strip()])
        rivin_puut = []
        for x in range(len(r.strip())):
            if r[x] == "#":
                puut.append((x, y))
                rivin_puut.append(x)
        puut_riveissä[y] = rivin_puut
        y += 1
    korkeus = y
    leveys = max(puu[0] for puu in puut) + 1


nelioita = 0
for pari in itertools.combinations(puut, 2):
    pari = sorted(pari)
    if pari[1][1] <= pari[0][1]:
        continue
    x0, y0 = pari[0]
    x1, y1 = pari[1]    
    dx = x1 - x0
    dy = y1 - y0

    if y1 + dx < 0 or x1 - dy < 0 or y0 + dx < 0 or x0 - dy < 0:
        continue
    try:
        if ruudukko[y1 + dx][x1 - dy] == "#" and ruudukko[y0 + dx][x0 - dy] == "#":
                nelioita += 1
    except IndexError:
        continue

print(f"Nelli {nelioita}")