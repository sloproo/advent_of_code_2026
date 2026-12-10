with open("input.txt") as f:
    rivit = [r.strip().split(" ")[-1] for r in f.readlines()]
    sana, alku, pituus = rivit[0], int(rivit[1]), int(rivit[2])

n = 0
while len(sana) < alku + pituus:
    sana += sana[n:1 + 2*n][::-1]
    n += 1

print(f"Salasana on {sana[alku-1:alku+pituus-1]}")
