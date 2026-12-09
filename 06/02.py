class Johdot:

    def __init__(self, tiedosto: str) -> None:
        self.valmis = False
        self.yhteydet = {}
        self.paikat = {}
        with open(tiedosto) as f:
            for r in f:
                eka, loput = r.strip().split("-")
                if eka not in self.yhteydet:
                    self.yhteydet[eka] = set(loput.split(","))
                else:
                    self.yhteydet[eka] = self.yhteydet[eka].union(set(loput.split(",")))
                for jama in loput.split(","):
                    if jama not in self.yhteydet:
                        self.yhteydet[jama] = {eka}
                    else:
                        self.yhteydet[jama].add(eka)
        

        self.kulmat = [y for y in self.yhteydet if len(self.yhteydet[y]) == 2]
        ekasta_kulmasta = list(self.yhteydet[self.kulmat[0]])
        self.kartta = [[self.kulmat[0], ekasta_kulmasta[0]], [ekasta_kulmasta[1]]]
        self.kaytetyt = {self.kulmat[0], ekasta_kulmasta[0], ekasta_kulmasta[1]}

    def lisaa_naapurit(self, y: int, x: int):
        viereiset = self.yhteydet[self.kartta[y][x]]
        ylarivi = True if y == 0  else False
        alarivi = True if y != 0 and len(self.yhteydet[self.kartta[y][0]]) == 2 else False
        vasen_reuna = True if x == 0 else False
        if len(self.kartta) -1 == y and not alarivi:
            for l in self.yhteydet[self.kartta[y][0]]:
                if l in self.kaytetyt:
                    continue
                elif l not in self.yhteydet[self.kartta[y-1][x+1]]:
                    self.kartta.append([l])
                    self.kaytetyt.add(l)

        if ylarivi == True:
            oikea_reuna = True if not vasen_reuna and len(viereiset) == 2 else False
        else:
            oikea_reuna = True if x == len(self.kartta[y-1]) - 1 else False
        for l in viereiset:
            if l in self.kaytetyt:
                continue
            if alarivi:
                self.kartta[y].append(l)
                self.kaytetyt.add(l)
                self.valmis = True
                break
            elif ylarivi:
                if l in self.yhteydet[self.kartta[y+1][-1]]:
                    self.kartta[y+1].append(l)
                else:
                    self.kartta[y].append(l)
                self.kaytetyt.add(l)
            else:
                if oikea_reuna:
                    self.kartta[y+1].append(l)
                elif vasen_reuna:
                    if l in self.yhteydet[self.kartta[y-1][x+1]]:
                        self.kartta[y].append(l)
                    else:
                        self.kartta.append([l])
                else:
                    if l in self.yhteydet[self.kartta[y-1][x+1]]:
                        self.kartta[y].append(l)
                    elif l in self.yhteydet[self.kartta[y+1][x-1]]:
                        self.kartta[y+1].append(l)
                    else:
                        raise LookupError("Tänne ei olisi pitänyt välirivillä päätyä")
                self.kaytetyt.add(l)

    def ekat_rivit(self):
        x, y = 0, 0
        while True:
            self.lisaa_naapurit(y, x)
            if len(self.yhteydet[self.kartta[y][x]]) == 2 and x != 0:
                break
            x += 1
        self.leveys = len(self.kartta[0])


    def seuraavat_rivit(self):
        y = 1
        while True:
            for x in range(self.leveys):
                self.lisaa_naapurit(y, x)
            if self.kartta[-1][-1] in self.kulmat:
                break
            y += 1
        self.korkeus = len(self.kartta)

    def keskella(self) -> str:
        return self.kartta[self.korkeus // 2][self.leveys // 2]

    def hae_paikat(self):
        for y in range(len(self.kartta)):
            for x in range(len(self.kartta[y])):
                self.paikat[self.kartta[y][x]] = (x, y)

    def pyorita(self):
        uusi_kartta = []
        for x in range(self.leveys):
            uusi_kartta.append([l for l in [self.kartta[y][x] for y in range(self.korkeus -1, -1, -1)]])
        self.kartta = uusi_kartta
        self.hae_paikat()

    def flippaa(self):
        uusi_kartta = []
        for y in range(self.korkeus):
            uusi_kartta.append(self.kartta[y][::-1])
        self.kartta = uusi_kartta
        self.hae_paikat()

    def tulosta_kartta(self):
        for y in range(self.korkeus):
            print("".join(self.kartta[y]))
        print()

    def orientoi(self) -> bool:
        orientoitavat = {}
        for i in [1, 2, 3, 2026]:
            # print(f"Valon {i} paikka on {self.paikat[str(i)]}")
            orientoitavat[i] = self.paikat[str(i)]
        return orientoitavat[1][0] + 9 == orientoitavat[3][0] and orientoitavat[1][1] + 5 == orientoitavat[3][1]


valot = Johdot("input.txt")
valot.ekat_rivit()
valot.seuraavat_rivit()
valot.hae_paikat()

orientoitu = valot.orientoi()
while not orientoitu:
    for _ in range(4):
        valot.pyorita()
        orientoitu = valot.orientoi()
        if orientoitu:
            print("Jiihaa")
            break
    if orientoitu:
        break
    valot.flippaa()

erox = 47 - valot.paikat["1"][0]
eroy = 30 - valot.paikat["1"][1]
maali = valot.paikat["2026"]
print(f"2026:n sijainti on ({maali[0] + erox}, {maali[1] + eroy})")