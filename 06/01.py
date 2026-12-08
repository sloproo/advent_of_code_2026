yhteydet = {}
with open("input.txt") as f:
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
x = 0
while kasvaa_oikealle:
    kasvaa_oikealle = False
    for l in yhteydet[kartta[y][x]]:
        if l in kaytetyt:
            pass
        elif rivi_alla and x > 0 and l in yhteydet[kartta[y+1][x-1]]:
            kartta[y+1].append(l)
        else:
            kartta[y].append(l)
            kaytetyt.add(l)
            kasvaa_oikealle = True
    if kasvaa_oikealle:
        x += 1

kartta[1] = kartta[1][:1]
print(kartta)
y = 1
x = 0
kasvaa_oikealle = True
rivi_alla = False

while kasvaa_oikealle:
    kasvaa_oikealle = False
    for l in yhteydet:  
        if l in kaytetyt:
            pass
        elif x == 0:
            if l in yhteydet[kartta[y-1][x+1]]:
                kartta[y].append(l)
                kaytetyt.add(l)
                kasvaa_oikealle = True
            elif not rivi_alla:
                kartta.append([l])
                kaytetyt.add(l)
                rivi_alla = True
            else:
                raise KeyError("Tänne ei pitäisi päästä, rivin alussa")
        elif rivi_alla and l in yhteydet[kartta[y+1][x-1]]:
            kartta[y+1].append(l)
            kaytetyt.add(l)
        elif x < len(kartta[y-1]) - 1 and l in yhteydet[kartta[y-1][x+1]]:
            kartta[y].append(l)
            kaytetyt.add(l)
            kasvaa_oikealle = True
        else:
            raise KeyError("Täällä ei pitäisi olla, edetään vaakaan")
        x += 1
        
    