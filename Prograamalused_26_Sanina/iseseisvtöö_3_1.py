#Ülesanne 10
for i in range(10):
    while True:
        try:
            a = float(input(f"{i + 1}. paar - esimene arv: "))
            b = float(input(f"{i + 1}. paar - teine arv: "))
            break
        except ValueError:
            print("Palun sisesta kehtiv arv.")
    if a > b:
        print(f"Suurem: {a}")
    elif b > a:
        print(f"Suurem: {b}")
    else:
        print("Võrdsed.")


print( )
#Ülesanne 12
while True:
    try:
        N = int(input("Niidukite arv N: "))
        m = float(input("Esimese niiduki tööaeg tundides m: "))
        if N > 0 and m >= 0:
            break
    except ValueError:
        print("Palun sisesta kehtiv arv.")

kokku = 0
praegune = m
for i in range(N):
    kokku += praegune
    praegune += 10 / 60

print(f"Kogu brigaad töötas kokku {kokku} tundi.")


print( )
#Ülesanne 13
kogus = 0
summa = 0

for i in range(100, 1001):
    if i % 7 == 0:
        print(i)
        kogus += 1
        summa += i

print(f"Arvude kogus: {kogus}")
print(f"Arvude summa: {summa}")


print( )
#Ülesanne 17
while True:
    try:
        arv = int(input("Sisesta täisarv korrutustabeli jaoks: "))
        break
    except ValueError:
        print("Palun sisesta kehtiv täisarv.")

for i in range(1, 10):
    print(f"{arv}*{i}={arv * i}")


print( )
#Ülesanne 31
while True:
    try:
        K = int(input("Mitu kotletti on (K)? "))
        M = int(input("Mitu kotletti mahub pannile (M > 0)? "))
        if K >= 0 and M > 0:
            break
        else:
            print("Kontrolli, et K >= 0 ja M > 0.")
    except ValueError:
        print("Palun sisesta kehtiv täisarv.")

tais_pannid = K // M
viimane_pann = K % M

print(f"Täis pannitäisi: {tais_pannid}")
print(f"Viimasele pannile jääb: {viimane_pann} kotletti")





while True:
    print("\nVali ülesanne:")
    print("1 - Ül 1 (15 arvust täisarvude loendamine)")
    print("2 - Ül 2 (summa 1..A)")
    print("3 - Ül 3 (8 arvu seast positiivsete korrutis)")
    print("4 - Ül 4 (ruudud 10..20)")
    print("5 - Ül 5 (N arvust negatiivsete summa)")
    print("6 - Ül 6 (N arvust negatiivsed, positiivsed, nullid)")
    print("7 - Ül 7 (jaguvus vahemikus A..B ja N arvu analüüs)")
    print("10 - Ülesanne 10 (10 arvu paari võrdlemine)")
    print("12 - Ülesanne 12 (niidukite kogu tööaeg)")
    print("13 - Ülesanne 13 (arvud 100..1000, mis jaguvad 7-ga)")
    print("17 - Ülesanne 17 (korrutustabel)")
    print("31 - Ülesanne 31 (kotletid ja pannid)")
    print("q - Välju programmist")

    valik = input("Sisesta ülesande number või 'q' väljumiseks: ").strip().lower()

    if valik == 'q':
        print("Programmist väljumine...")
        break

    elif valik == '1':
        # Ül 1
        i = 0  # loendur
        kogus = 0
        while i < 15:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    kogus += 1
                i += 1
            except ValueError:
                print("Palun sisesta kehtiv arv.")
        print("Täisarve:", kogus)

    elif valik == '2':
        # Ül 2
        try:
            A = int(input("Sisesta arv A: "))
            if A > 0:
                summa = 0
                for i in range(1, A + 1):
                    summa += i
                print("Summa:", summa)
            else:
                print("Palun sisesta positiivne täisarv.")
        except ValueError:
            print("Palun sisesta kehtiv täisarv.")

    elif valik == '3':
        # Ül 3
        try:
            korrutis = 1
            for i in range(8):
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            print("Positiivsete arvude korrutis:", korrutis)
        except ValueError:
            print("Palun sisesta ainult number.")

    elif valik == '4':
        # Ül 4
        for i in range(10, 21):
            print(f"{i} ruut on {i ** 2}")

    elif valik == '5':
        # Ül 5
        try:
            N = int(input("Mitu arvu sisestad (N)? "))
            summa = 0
            for i in range(N):
                arv = float(input(f"{i + 1}. arv: "))
                if arv < 0:
                    summa += arv
            print("Negatiivsete arvude summa:", summa)
        except ValueError:
            print("Palun sisesta kehtiv arv!")

    elif valik == '6':
        # Ül 6
        try:
            N = int(input("Mitu arvu sisestad (N)? "))
            neg = 0
            pos = 0
            nullid = 0
            for i in range(N):
                arv = float(input(f"{i + 1}. arv: "))
                if arv < 0:
                    neg += 1
                elif arv > 0:
                    pos += 1
                else:
                    nullid += 1
            print("Negatiivseid:", neg)
            print("Positiivseid:", pos)
            print("Nulle:", nullid)
        except ValueError:
            print("Palun sisesta kehtiv arv!")

    elif valik == '7':
        # Ül 7
        while True:
            try:
                A = int(input("Sisesta vahemiku algus A: "))
                B = int(input("Sisesta vahemiku lõpp B: "))
                K = int(input("Sisesta jagaja K (K != 0): "))
                if K != 0:
                    break
                else:
                    print("K ei tohi olla 0.")
            except ValueError:
                print("Palun sisesta kehtiv täisarv.")

        for i in range(A, B + 1):
            if i % K == 0:
                print(i)

        pos_kogus = 0
        neg_kogus = 0
        null_kogus = 0

        while True:
            try:
                N = int(input("Sisesta arv N > 0: "))
                if N > 0:
                    break
                else:
                    print("N peab olema suurem kui 0.")
            except ValueError:
                print("Palun sisesta kehtiv täisarv.")

        for i in range(N):
            while True:
                try:
                    arv = float(input(f"{i + 1}. arv: "))
                    break
                except ValueError:
                    print("Palun sisesta kehtiv arv.")
            if arv < 0:
                print("Negatiivne arv.")
                neg_kogus += 1
            elif arv > 0:
                print("Positiivne arv.")
                pos_kogus += 1
            else:
                print("Null.")
                null_kogus += 1

        print("Positiivseid:", pos_kogus)
        print("Negatiivseid:", neg_kogus)
        print("Nulle:", null_kogus)

    elif valik == '10':
        # Ülesanne 10
        for i in range(10):
            while True:
                try:
                    a = float(input(f"{i + 1}. paar - esimene arv: "))
                    b = float(input(f"{i + 1}. paar - teine arv: "))
                    break
                except ValueError:
                    print("Palun sisesta kehtiv arv.")
            if a > b:
                print(f"Suurem: {a}")
            elif b > a:
                print(f"Suurem: {b}")
            else:
                print("Võrdsed.")

    elif valik == '12':
        # Ülesanne 12
        while True:
            try:
                N = int(input("Niidukite arv N: "))
                m = float(input("Esimese niiduki tööaeg tundides m: "))
                if N > 0 and m >= 0:
                    break
                else:
                    print("Palun sisesta N > 0 ja m >= 0.")
            except ValueError:
                print("Palun sisesta kehtiv arv.")

        kokku = 0
        praegune = m
        for i in range(N):
            kokku += praegune
            praegune += 10 / 60

        print(f"Kogu brigaad töötas kokku {kokku} tundi.")

    elif valik == '13':
        # Ülesanne 13
        kogus = 0
        summa = 0

        for i in range(100, 1001):
            if i % 7 == 0:
                print(i)
                kogus += 1
                summa += i

        print(f"Arvude kogus: {kogus}")
        print(f"Arvude summa: {summa}")

    elif valik == '17':
        # Ülesanne 17
        while True:
            try:
                arv = int(input("Sisesta täisarv korrutustabeli jaoks: "))
                break
            except ValueError:
                print("Palun sisesta kehtiv täisarv.")

        for i in range(1, 10):
            print(f"{arv}*{i}={arv * i}")

    elif valik == '31':
        # Ülesanne 31
        while True:
            try:
                K = int(input("Mitu kotletti on (K)? "))
                M = int(input("Mitu kotletti mahub pannile (M > 0)? "))
                if K >= 0 and M > 0:
                    break
                else:
                    print("Kontrolli, et K >= 0 ja M > 0.")
            except ValueError:
                print("Palun sisesta kehtiv täisarv.")

        tais_pannid = K // M
        viimane_pann = K % M

        print(f"Täis pannitäisi: {tais_pannid}")
        print(f"Viimasele pannile jääb: {viimane_pann} kotletti")

    else:
        print("Viga: Palun sisesta kehtiv ülesande number või 'q' väljumiseks.")