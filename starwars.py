class Karakter:
    def __init__(self,nev:str,rend:str,lezerkard:str,midiklorian:int):
        self.Nev = nev
        self.Rend = rend
        self.Lezerkard = lezerkard
        self.Midiklorian = midiklorian
    def __str__(self):
        return f"{self.Nev:25}| {self.Rend:6}| {self.Lezerkard:6}| {self.Midiklorian}"

#függvény 1 - Írj egy függvényt, ami meghíváskor visszaadja az átlagos midikloriánszámot!
def atlagosMidiklorian(lista):
    midiklorianok = []
    for karakter in lista:
        midiklorianok.append(karakter.Midiklorian)
    return sum(midiklorianok)/len(midiklorianok)

#függvény 2 - Írj egy függvényt, ami kiírja azokat, akiknek a midiklorián száma nagyobb az átlagnál!
def nagyobbAtlag():
    for karakter in karakterek:
        if karakter.Midiklorian>atlagosMidiklorian(karakterek):
            print(karakter)

#adatok beolvasása fájlból és tárolása objektumlistában
karakterek = []
with open("star-wars.csv","r",encoding="utf-8") as fajl:
    fajl.readline()
    for sor in fajl:
        darabol = sor.split(',')
        peldany = Karakter(darabol[0],darabol[1],darabol[2],int(darabol[3]))
        karakterek.append(peldany)

#Listázd ki a Jediket. Hány Jedi van összesen.
print("\n1.feladat")
jediDb = 0
for karakter in karakterek:
    if karakter.Rend == "Jedi":
        print(karakter)
        jediDb +=1
print(f"A jedik száma: {jediDb}")

#Melyik Sith rendelkezik a legnagyobb midikloriánszámmal?
print("\n2.feladat")
maxMidiklorian = 0
legerosebbSith = ""
for karakter in karakterek:
    if karakter.Rend == "Sith" and karakter.Midiklorian>maxMidiklorian:
        maxMidiklorian = karakter.Midiklorian
        legerosebbSith = karakter.Nev
print(f"A legerősebb Sith: {legerosebbSith}, midiklorián száma: {maxMidiklorian}")

#Kik azok a Jedik, akik piros lézerkardot birtokolnak?
print("3.feladat")
for karakter in karakterek:
    if karakter.Rend == "Jedi" and karakter.Lezerkard == "Piros":
        print(karakter)

#Melyik Jedi rendelkezik a legkisebb midikloriánszámmal?
print("\n4.feladat")
minMidiklorian = 20000
leggyengebbJedi = ""
for karakter in karakterek:
    if karakter.Rend == "Jedi" and karakter.Midiklorian<minMidiklorian:
        minMidiklorian = karakter.Midiklorian
        leggyengebbJedi = karakter.Nev
print(f"A leggyengébb Jedi: {leggyengebbJedi}, midiklorián száma: {minMidiklorian}")

#Milyen színű lézerkardja van Ashoka Tanonak?
print("\n5.feladat \n Ahsoka Tano lézerkardja: ", end="")
for karakter in karakterek:
    if karakter.Nev == "Ahsoka Tano":
        print(karakter.Lezerkard)

#függvény 1 meghívása
print(f"Az átlagos midiklorianszám: {atlagosMidiklorian(karakterek):.0f}")

#függvény 2 meghívása
nagyobbAtlag()

