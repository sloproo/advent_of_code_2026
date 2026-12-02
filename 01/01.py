with open("input.txt") as f:
    tavarat = []
    for r in f:
        tavarat.append(int(r.strip()))

erilliset = set(tavarat)
maarat = []
for id in erilliset:
    maarat.append((id, tavarat.count(id)))

lajiteltu = sorted(maarat, key=lambda tavara: tavara[1], reverse=True)
print(lajiteltu[0][0] * lajiteltu[1][0] * lajiteltu[2][0])
