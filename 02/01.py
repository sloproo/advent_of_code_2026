def matka(eka: str, toka: str) -> int:
    kuvio = "roygbv"
    alku = kuvio.find(eka)
    loppu = kuvio.find(toka)
    if loppu > alku:
        return loppu - alku
    else:
        return 6 + loppu - alku

with open("input.txt") as f:
    reitti = f.readline().strip()

kuljettu = matka("r", reitti[0])
for i in range(len(reitti) -1):
    kuljettu += matka(reitti[i], reitti[i+1])

print(f"Matkaa kuljettiin {kuljettu}")