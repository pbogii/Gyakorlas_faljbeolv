diafilm = []
with open('filmek.txt', 'r', encoding='utf-8') as forrasfajl:
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        film = {'cim': adatok[0],
                'megjel_ev': int(adatok[1]),
                'kockak': int(adatok[2]),
                'szin': int(adatok[3])}
        diafilm.append(film)

print(f'{diafilm=}')

#3.2. feladat
hanyfilm = []
for film in diafilm:
    hanyfilm.append(adatok[0])
szamlalo= len(hanyfilm)

print(f"Az állományban {szamlalo} db diafilm adatai szerepelnek.")



#3.3. feladat

legregebbi_film = diafilm[1]['megjel_ev']
legregebbi = diafilm[1]

for film in diafilm:
    if film['megjel_ev'] < legregebbi_film:
        legregebbi_film =  film['megjel_ev']
        legregebbi = film

print(f"A legrégebben megjelent diafilm:{legregebbi}")  

#3.4. feladat
filmek = []
evszam_ker = int(input("Írjhon be egy évszámot:"))

for film in diafilm:
    if film['megjel_ev'] == evszam_ker:
        filmek.append(film['cim'])

print(f"{evszam_ker}-ban megjelent diafilmek: {filmek}")


#3.5. feladat

szinesek = []

for film in diafilm:
    if film['szin'] == -1:
        szinesek.append(film['kockak'])
atlag_kocka = sum(szinesek) / len(szinesek) 

print(f" A színes diafilmek átlagos hossza {atlag_kocka} kocka.")
