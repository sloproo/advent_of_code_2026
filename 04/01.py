with open("input.txt") as f:
    koodit = [r.strip().replace("?", "#") for r in f]

def pilko(koodi: str, pituus: int) -> list:
    osat = [koodi[i * pituus:(i+1) * pituus] for i in range(len(koodi) // pituus)]
    if len(koodi) % pituus != 0:
        osat.append(koodi[-(len(koodi) % pituus):] + "#" * (pituus - (len(koodi) % pituus)))
    return osat

yhteispituus = 0
for koodi in koodit:
    for pituus in range(1, len(koodi) +1):
        palat = pilko(koodi, pituus)
        for kohta in range(pituus):
            paikan_kirjaimet = {pala[kohta] for pala in palat}
            if len(paikan_kirjaimet) > 2 or (len(paikan_kirjaimet) == 2 and "#" not in paikan_kirjaimet):
                break
        else:
            print(f"Koodin {koodi} lyhyin pätkän pituus = {pituus}")
            yhteispituus += pituus
            break

print(f"Kaikkien koodien vähimpien tulostusnaputusten summa on {yhteispituus}")
