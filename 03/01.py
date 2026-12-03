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
for i in range(korkeus):
    try:
        for pari in itertools.combinations(puut_riveissä[i], 2):
            ero = pari[1] - pari[0]
            if (pari[0], i + ero) in puut and (pari[1], i + ero) in puut:
                nelioita += 1

    except KeyError:
        continue

print(f"Neliöitä on {nelioita}")