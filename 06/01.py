class Johdot:

    def __init__(self, tiedosto: str) -> None:
        self.valmis = False
        self.yhteydet = {} 
        with open("input.txt") as tiedosto:
            for r in tiedosto:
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
        print(self.kartta)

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

    def tee_kartta(self):
        while not len(self.kaytetyt) == len(self.yhteydet):
            for y in range(len(self.kartta)):
                x = len(self.kartta[y]) - 1
                self.lisaa_naapurit(y, x)

    def tulosta_kartta(self):
        print(self.kartta)



valot = Johdot("alku.txt")
valot.tee_kartta()
print(valot.kartta)
