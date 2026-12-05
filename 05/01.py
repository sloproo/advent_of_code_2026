import re
import itertools

with open("input.txt") as f:
    napit = f.readline().strip()[1:-1].split("] [")

def paina(luku: int, nappi: str) -> int:
    if "*" in nappi:
        return int(nappi[1:]) * luku
    elif "/" in nappi:
        return luku // int(nappi[1:])
    elif "->" in nappi:
        muutos = [nro for nro in nappi.split("->")]
        if muutos[0] in str(luku):
            return int(str(luku).replace(muutos[0], muutos[1]))
        else:
            return luku
    elif nappi == "oct":
        return int(oct(luku)[2:])
    elif nappi == "bksp":
        return luku // 10
    else:
        return luku * 10 + int(nappi)

tulokset = set()
for painallukset in itertools.product(napit, repeat=3):
    luku = 0
    for nappi in painallukset:
        luku = paina(luku, nappi)
    tulokset.add(luku)

print(f"Kaikkien mahdollisten aikojen summa on {sum(tulokset)}")
