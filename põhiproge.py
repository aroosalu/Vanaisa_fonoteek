# impordime klassi Laul failist laul.py
from laul import Laul
import csv

def intinput(tekst):
    while True:
        try:
            a = int(input(tekst))
        except:
            print("proovi uuesti")
            continue
        return a


tabel = []
# loeme CSV faili järjendisse "tabel" eriti cooli trikiga
# veergude eraldajaks on semikoolon (;)
with open("laulud.csv", encoding="utf-8") as fail:
    csv_fail = csv.reader(fail, delimiter=";")
    for rida in csv_fail:
        tabel.append(rida)

# järjend "tabel" koosneb nüüd sellistest ridadest, mis tegelt on ise väikesed järjendid:
# esimene rida: ['A Boogie Wit da Hoodie', 'Bleed']
# teine rida: ['A Boogie Wit da Hoodie', 'Cinderella Story']
# jne

# see on järjend, kuhu loobime kõik objektid
laulud = []
# jookseme üle tabeli ridade
for rida in tabel:
    # teeme uue objekti "laul"
    # klassi Laul __init__ meetodile saadetakse siit pealkiri (rida[1]) ja esitaja (rida[0])
    laul = Laul(rida[1], rida[0], rida[2])
    # ja lisame objekti "laul" järjendisse "laulud"
    # OMG kui äge, et objekte saab ka järjendisse lisada
    # ei peagi iga objekti jaoks uut muutujat võtma!
    laulud.append(laul)

sort_laulud = sorted(laulud, key=lambda laul: laul.loendur)

# nüüd on meil järjend "laulud", kus on umbes 10 000 objekti "laul", naiss!

kas_jatkata = True
while kas_jatkata:
    print("Tee valik, kuidas soovid laulu otsida:")
    print("1: otsing laulu pealkirja järgi")
    print("2: otsing artisti järgi")
    print("3: otising esituste järgi")

    valik = input("Valik [1, 2, 3]: ")

    if valik == "1":
        otsitav = input("Sisesta otsitav laul (osa pealkirjast): ")
        # vaata läbi laulud
        for laul in laulud:
            # kui leiad pealkirjast otsitava sõna, siis näita laulu andmed
            if otsitav.lower() in laul.pealkiri.lower():
                laul.näita()
    elif valik == "2":
        otsitav = input("Sisesta otsitav artist (osa nimest): ")
        for laul in laulud:
            # kui leiad esitaja nimest otsitava sõna, siis näita laulu andmed
            if otsitav.lower() in laul.esitaja.lower():
                laul.näita()
    elif valik == "3":
        otsitav = intinput("Sisesta kordade arv:")
        print(otsitav)
        i = 1
        for laul in sort_laulud:
            if otsitav < int(laul.loendur):
                if i <= 10:
                    laul.näita()
                    i += 1
                else:
                    veel = input("Kas soovid veel 10? (Jah/Ei või J/E)")
                    if veel.lower() == "j" or veel.lower() == "jah":
                        i = 1
                    else:
                        break
            
    else:
        print("Valik ei olnud 1 ega 2. Hüvasti!")
        kas_jatkata = False
    print("++++++++++++++++++++++++++++++++++++++++")
