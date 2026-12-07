yhteydet = {}
with open("alku.txt") as f:
    for r in f:
        eka, loput = r.strip().split("-")
        if eka not in yhteydet:
            yhteydet[eka] = set(loput.split(","))
        else:
            yhteydet[eka].union(set(loput.split(",")))
        for jama in loput.split(","):
            if jama not in yhteydet:
                yhteydet[jama] = {eka}
            else:
                yhteydet[jama].add(eka)

kulmat = [y for y in yhteydet if len(yhteydet[y]) == 2]
ekasta_kulmasta = list(yhteydet[kulmat[0]])
kartta = [[kulmat[0], ekasta_kulmasta[0]], [ekasta_kulmasta[1]]]
kaytetyt = {kulmat[0], ekasta_kulmasta[0], ekasta_kulmasta[1]}
y = 0
kasvaa_alas = True
kasvaa_oikealle = True

print(kartta)
while kasvaa_oikealle:
    kasvaa_oikealle = False
    v0 = kartta[y][-1]
    for l in yhteydet[v0]:
        if l in kaytetyt:
            continue
        elif l in yhteydet[kartta[y+1][-1]]:
            if len(kartta) > y:
                kartta[y+1].append(l)
                kaytetyt.add(l)
                kasvaa_alas = True
            continue
        else:
            kartta[y].append(l)
            kaytetyt.add(l)
            kasvaa_oikealle = True
            continue
    print(kartta)
    v1 = kartta[y+1][-1]
    for l in yhteydet[v1]:
        if l in kaytetyt:
            continue
        else:
            

    
print(kartta)


