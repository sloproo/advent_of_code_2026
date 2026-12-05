import re
import itertools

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

kokeiltavat = [0]
kalutut = []
tulokset = set()
for painallukset in itertools.product(napit, repeat=3):
    luku = 0
    for nappi in painallukset:
        luku = paina(luku, nappi)
    tulokset.add(luku)

print(f"Kaikkien mahdollisten aikojen summa on {sum(tulokset)}")
