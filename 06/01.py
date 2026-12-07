yhteydet = {}
with open("alku.txt") as f:
    for r in f:
        eka, loput = r.strip().split("-")
        if eka not in yhteydet:
            yhteydet[eka] = set(loput.split(","))
        else:
            yhteydet[eka] = yhteydet[eka].union(set(loput.split(",")))
        for jama in loput.split(","):
            if jama not in yhteydet:
                yhteydet[jama] = {eka}
            else:
                yhteydet[jama].add(eka)

kulmat = [y for y in yhteydet if len(yhteydet[y]) == 2]
reunat = {y for y in yhteydet if len(yhteydet[y]) == 3}.union(kulmat)

kartta = [[kulmat[0]]]
kaytetyt = {kulmat[0]}
reunat.remove(kulmat[0])

alut = list(yhteydet[kulmat[0]])
kartta[0].append(alut[0])
kartta.append([alut[1]])
print(kartta)
