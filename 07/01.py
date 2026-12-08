paikat = {}

with open("input.txt") as f:
    for r in f:
        nimi = r.split(" ")[0]
        if "at" in r:
            paikat[nimi] = tuple([int(n) for n in r.split(" ")[-1].strip().split(",")])
        elif "from" in r:
            suhde = tuple(int(n) for n in r.split(" ")[2].split(","))
            refe = r.strip().split(" ")[-1]
            paikat[nimi] = ("from", suhde, refe)
        elif "between" in r:
            sanat = r.strip().split(" ")
            refe1, refe2 = sanat[-3], sanat[-1]
            paikat[nimi] = ("between", refe1, refe2)


def etsi(paikka: str) -> tuple:
    if len(paikat[paikka]) == 2:
        return (paikat[paikka])
    elif paikat[paikka][0] == "from":
        refe = etsi(paikat[paikka][2])
        return (paikat[paikka][1][0] + refe[0], paikat[paikka][1][1] + refe[1])
    elif paikat[paikka][0] == "between":
        refe1 = etsi(paikat[paikka][1])
        refe2 = etsi(paikat[paikka][2])
        return ((refe1[0] + refe2[0]) // 2, (refe1[1] + refe2[1]) // 2)
    
print(etsi("SHOVEL"))