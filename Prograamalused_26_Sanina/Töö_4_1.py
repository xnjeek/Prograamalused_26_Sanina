from random import *


#Eelmise tunni ülesanded
#1 ülesanne
tooted=['piim', 'leib', 'või']
print("Tooted enne muutmist:", tooted)
tooted.append('juust')
print("Tooted pärast juustu lisamist:", tooted)
tooted.insert(0, 'munad')
print("Tooted pärast munade lisamist:", tooted)
tooted.remove('või')
print("Tooted pärast või eemaldamist:", tooted)
tooted.sort() 
print("Tooted pärast sorteerimist:", tooted)
for i, toode in enumerate(tooted, 1):
    print(f"{i}. {toode}")
print("Tooted kokku: ", len(tooted))


from random import *
hinnad=[]
for toode in tooted:
    hind = round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tooted ja hinnad: ")
for i in range(len(tooted)):
    print(f"{tooted[i]}: {hinnad[i]} €")
arve=[]
kokku=0
for ost in tooted:
    while True:
        vastus = input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()
        if vastus in ['jah', 'ei']:
            break
        else:
            print("Palun sisesta 'jah' või 'ei'.")
    if vastus == 'jah':
        while True:
            kogus = input(f"Kui palju {ost} soovid osta? ")
            if kogus.isdigit() and int(kogus) > 0:
                kogus = int(kogus)
                break
            else:
                print("Palun sisesta positiivne täisarv.")
        summa = kogus * hinnad[tooted.index(ost)]
        kokku += summa
        print(f"Ostetud: {kogus} x {ost} = {summa:.2f} €")
        arve.append((ost, kogus, hinnad[tooted.index(ost)], summa))
if kokku==0:
    print("Sa ei ostnud midagi. ")
else:
    print(f"\nArve nr {randint(1000, 9999)}:")
    for ost, kogus, hind, summa in arve:
        print(f"{ost}: {kogus} x {hind:.2f} € = {summa:.2f} €")
    print(f"Kokku: {kokku:.2f} €")



#2 ülesanne
hinded=[]
for i in range(randint(1,5),randint(5,50)): 
    hinne=randint(1,5) 
    hinded.append(hinne)
print("Hinded:", hinded)
print("Hindete arv:", len(hinded))
keskmine = round(sum(hinded)/len(hinded),2)
print("Keskmine hinne:", keskmine)
print("Parim hinne:", max(hinded))
print("Halvim hinne:", min(hinded))
print("Viiteid on:", hinded.count(5))




#Täna tunni ülesanded
#Tase 1
#Ülesanne 2_3
vanused = [15, 22, 18, 45, 31, 12, 60, 27]
print("Vanused:", vanused)
print("Suurim vanus:", max(vanused))
print("Väikseim vanus:", min(vanused))
print("Kogusumma:", sum(vanused))
print("Keskmine vanus:", round(sum(vanused) / len(vanused), 2))





#Tase 2
#Ülesanne 2_1
kasutaja_nimed = []
for i in range(5):
    nimi = input(f"Sisesta {i+1}. nimi: ").strip().capitalize()
    kasutaja_nimed.append(nimi)

print("Nimed tähestiku järjekorras:", sorted(kasutaja_nimed))
print("Viimasena lisatud nimi:", kasutaja_nimed[-1])

while True:
    print("\n1 - lisa nimi, 2 - muuda nime, 3 - kuva loend, 0 - välju")
    valik = input("Vali tegevus: ").strip()
    if valik == '1':
        uus = input("Sisesta uus nimi: ").strip().capitalize()
        kasutaja_nimed.append(uus)
    elif valik == '2':
        print("Praegused nimed:", kasutaja_nimed)
        vana = input("Millist nime muuta? ").strip().capitalize()
        if vana in kasutaja_nimed:
            kasutaja_nimed[kasutaja_nimed.index(vana)] = input("Uus nimi: ").strip().capitalize()
            print("Muudetud!")
        else:
            print("Nime ei leitud.")
    elif valik == '3':
        print("Nimed:", sorted(kasutaja_nimed))
    elif valik == '0':
        break
    else:
        print("Vale valik!")


#Ülesanne 15
arv = [1, 2, 3, 4]
eesti = ['üks', 'kaks', 'kolm', 'neli']
inglise = ['one', 'two', 'three', 'four']
itaalia = ['uno', 'due', 'tre', 'quattro']

for i in range(len(arv)):
    print(f"{arv[i]} – {eesti[i]} – {inglise[i]} – {itaalia[i]}")

# Lisame kaks uut elementi
arv.extend([5, 6])
eesti.extend(['viis', 'kuus'])
inglise.extend(['five', 'six'])
itaalia.extend(['cinque', 'sei'])

print("Kas sõna 'tre' on itaalia loendis?", 'tre' in itaalia)
print("Eesti tähestiku järjekorras:", sorted(eesti))
print("Inglise tähestiku järjekorras:", sorted(inglise))
print("Itaalia tähestiku järjekorras:", sorted(itaalia))


#Tase 3
#Ülesanne 9
while True:
    nimi = input("Sisesta oma nimi: ").strip()
    if nimi.isalpha():
        break
    print("Nimi tohib sisaldada ainult tähti!")

print(f"Tere, {nimi.capitalize()}!")
taishaalikud_loend = "aeiouõäöü"
th_arv = 0 # гласные (täishäälikud)
kh_arv = 0 # согласные (kaashäälikud)
unikaalsed_tahed = []

for taht in nimi.lower():
    if taht in taishaalikud_loend:
        th_arv += 1
    else:
        kh_arv += 1
    if taht not in unikaalsed_tahed:
        unikaalsed_tahed.append(taht)

print("Tähti kokku:", len(nimi))
print("Täishäälikuid:", th_arv)
print("Kaashäälikuid:", kh_arv)
print("Tähed tähestiku järjekorras (kordusteta):", sorted(unikaalsed_tahed))


#Ülesanne 10
tootajad = ['Mari', 'Jüri', 'Kati', 'Peeter', 'Anna', 'Toomas']
palgad = [1500, 2400, 1800, 3100, 1650, 2200]
vanused = [25, 42, 30, 50, 28, 37]

max_palk = max(palgad)
max_tootaja = tootajad[palgad.index(max_palk)]
keskmine_palk = round(sum(palgad) / len(palgad), 2)

ule_keskmise = 0
vanused_alla = []
vanused_ule = []

for i in range(len(tootajad)):
    if palgad[i] > keskmine_palk:
        ule_keskmise += 1
        vanused_ule.append(vanused[i])
    else:
        vanused_alla.append(vanused[i])

print(f"Suurima palgaga töötaja: {max_tootaja} ({max_palk} €)")
print(f"Keskmine palk: {keskmine_palk} €")
print(f"Üle keskmise teenib: {ule_keskmise} töötajat")
print(f"Keskmine vanus (palk <= keskmine): {round(sum(vanused_alla)/len(vanused_alla), 1)}")
print(f"Keskmine vanus (palk > keskmine): {round(sum(vanused_ule)/len(vanused_ule), 1)}")