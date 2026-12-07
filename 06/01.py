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
ekasta_kulmasta = list(yhteydet[kulmat[0]])
kartta = [[kulmat[0]], [ekasta_kulmasta[0]]]
kaytetyt = {kulmat[0], ekasta_kulmasta[0]}
y = 0
rivi_alla = True
kasvaa_oikealle = True

print(kartta)
while len(kaytetyt) < len(yhteydet):
    x = 0
    while kasvaa_oikealle:
        kasvaa_oikealle = False
        for l in yhteydet[kartta[y][x]]:
            if l in kaytetyt:
                pass
            elif rivi_alla and x > 0 and l in yhteydet[kartta[y+1][x-1]]:
                kartta[y+1].append(l)
                kaytetyt.add(l)
            else:
                kartta[y].append(l)
                kaytetyt.add(l)
                kasvaa_oikealle = True
    if kasvaa_oikealle:
        x += 1
    print(kartta)

    if rivi_alla:
        y += 1    
        rivi_alla = False
    for l in yhteydet[kartta[y][0]]:
        if l in kaytetyt or l in yhteydet[kartta[y-1][1]]:
            pass
        else:
            kartta.append([l])
            kaytetyt.add(l)
            kasvaa_oikealle = True
            rivi_alla = True
            

    
    print(kartta)


