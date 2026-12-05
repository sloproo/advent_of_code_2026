with open("input.txt") as f:
    napit = f.readline().strip()[1:-1].split("] [")

def paina(luku: int, nappi: str) -> int:
    if "*" in nappi:
        palautettava = int(nappi[1:]) * luku
    elif "/" in nappi:
        palautettava = luku // int(nappi[1:])
    elif "->" in nappi:
        muutos = [nro for nro in nappi.split("->")]
        if muutos[0] in str(luku):
            palautettava = int(str(luku).replace(muutos[0], muutos[1]))
        else:
            palautettava = luku
    elif nappi == "oct":
        palautettava = int(oct(luku)[2:])
    elif nappi == "bksp":
        palautettava = luku // 10
    else:
        palautettava = luku * 10 + int(nappi)
    if palautettava < 10000:
        return palautettava
    else:
        return luku

kokeiltavat = {0}
kalutut = set()
tulokset = set()
uudet = {0}

while len(uudet) > 0:
    uudet = set()
    for luku in kokeiltavat:
        for nappi in napit:
            tulos = paina(luku, nappi)
            if tulos not in tulokset:
                tulokset.add(tulos)
                uudet.add(tulos)
    kokeiltavat = uudet

print(f"Kaikkien mahdollisten tulosten summa on {sum(tulokset)}")
