with open("input.txt") as f:
    rivit = [r.strip().split(" ")[-1] for r in f.readlines()]
    juurisana, sal_alku, sal_pituus = rivit[0], int(rivit[1]) - 1, int(rivit[2])
# salasanan_loppu = 100000000000000 + alku + sal_pituus

def hae_kohta(k: int, juurisana: str) -> int:
    if k < len(juurisana):
        return k
    n = 0
    pituus = len(juurisana)
    while k >= pituus:
        n += 1
        pituus += n

    # print(f"Päästy ad kohta {k} (lähtö nollasta)")
    # print(f"Koko rotlan pituus: {pituus:,}")
    # print(f"Haetun paikan etäisyys lopusta: {(lopusta := pituus - 2 - k)}")
    lopusta = pituus - 2 - k
    # print(f"Kierroksia meni {n:,}")
    # print(f"Viimeisenä lisätyn pätkän pituus: {n:,}")
    # print(f"Haettu paikka kopioitu kohdasta {(palautettava := n + lopusta)}")
    palautettava = n + lopusta
    return palautettava

loppuvastaus = ""

for k in range(sal_alku, sal_alku + sal_pituus):
    while len(juurisana) - 1 < k:
        k = hae_kohta(k, juurisana)
    loppuvastaus += juurisana[k]

print("\n" + loppuvastaus)
