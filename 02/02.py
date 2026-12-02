def matka(eka: str, toka: str) -> int:
    kuvio = "roygbv"
    alku = kuvio.find(eka)
    loppu = kuvio.find(toka)
    if loppu > alku:
        return loppu - alku
    else:
        return 6 + loppu - alku

with open("input.txt") as f:
    kaskyt = f.readline().strip()

kuvio = "roygbv"
reitti = ""
maarat = {}
for k in kuvio:
    maarat[k] = kaskyt.count(k)
    if maarat[k] > 0:
        reitti += k


kuljettu = matka("r", reitti[0]) + (maarat[reitti[0]] - 1)* 6
for i in range(len(reitti) -1, 0, -1):
    kuljettu += matka(reitti[i], reitti[i-1])
    kuljettu += 6 * ((maarat[reitti[i]]) - 1)
    
print(f"Matkaa kuljettiin {kuljettu}")