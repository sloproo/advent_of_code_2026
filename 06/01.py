yhteydet = {}
with open("alku.txt") as f:
    for r in f:
        eka, loput = r.strip().split("-")
        if eka not in yhteydet:
            yhteydet[eka] = loput.split(",")
        else:
            yhteydet[eka] += loput.split(",")
        for jama in loput.split(","):
            if jama not in yhteydet:
                yhteydet[jama] = [eka]
            else:
                yhteydet[jama].append(eka)

kulmat = [y for y in yhteydet if len(yhteydet[y]) == 2]
kartta = [[kulmat[0], yhteydet[kulmat[0]][0]], [yhteydet[kulmat[0]][1]]]
kaytetyt = {kulmat[0], yhteydet[kulmat[0]][0], yhteydet[kulmat[0]][1]}
y = 0

while len(kaytetyt) < len(yhteydet):
    v0, v1 = kartta[y][-1], kartta[y+1][-1]
    for l in yhteydet[v0]:
        if l in kaytetyt:
            continue
        elif l in yhteydet[kartta[y+1][-1]]:
            if len(kartta[y]) == len(kartta[y+1]) + 1:
                kartta[y+1].append(l)
                kaytetyt.add(l)
            continue
        else:
            kartta[y].append(l)
            kaytetyt.add(l)
            continue
    print(kartta)
    if len(kartta[y+1]) == len (kartta[y]):
        for l in yhteydet[kartta[y+1][0]]:
            if l in kaytetyt:
                continue
            else:
                kartta.append([l])
                kaytetyt.add(l)
                kartta.append([])
                y += 2
    print(kartta)


print(kartta)


