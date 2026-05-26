import time
import ra

print("    --MISJA ROBOTA--")
print("poziom trudności: średni")
print("")
print("podaj nazwę swojego robota: ")
nazwa = input()

time.sleep(1)
print(3)
time.sleep(1)
print(2)
time.sleep(1)
print(1)
time.sleep(1)
print("start przygody")

time.sleep(1)
print("twoim celem jest zebranie 4 beczek z sokiem malinowym, by siebie naładować")
time.sleep(3)
print("")
print("miejsce rozpoczęcia: x = 0, y = 0")
print("wielkość maty to od x -50 do 50 i y -50 do 50")
print("")
print("masz moc teleportacji po zbiorze soku do startu")
print("")

x = 0
y = 0

time.sleep(1)
print("pierwszą przeszkodę masz na x",int(random.uniform(-50, -1)), " i y", int(random.uniform(-50, -1)))
print("drugą przeszkodę masz na x",int(random.uniform(1, 50)), " i y", int(random.uniform(1, 50)))
time.sleep(1)
print("beczki masz na kordynatach (0, 49) ; (0, -49) ; (49, 0) ; (-49, 0)")
time.sleep(1)
print("")
print("gdzie najpierw idziesz po beczkę. Na (wskaż cyfrę): ")
print("1. prawo")
print("2. lewo")
print("3. góra")
print("4. dół")
kierunek = int(input())

if kierunek == 1:
    while x <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x + 1

if kierunek == 2:
    while x >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x - 1

if kierunek == 3:
    while y <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y + 1

if kierunek == 4:
    while y >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y - 1
time.sleep(0.5)

print("gratulację, zdobyłeś pierwszą beczkę")

time.sleep(0.5)
print("wracamy")
time.sleep(2)
print("teleportacja")

time.sleep(0.2)
print(".")
time.sleep(0.2)
print("..")
time.sleep(0.2)
print("...")
time.sleep(0.2)
print("....")
time.sleep(0.2)
print(".....")
time.sleep(0.2)
print("......")
time.sleep(0.2)
print(".......")
time.sleep(0.2)
print("........")
time.sleep(0.2)
print(".........")
time.sleep(0.2)
print("..........")
time.sleep(1)
x = 0
y = 0
print("twoje kordynaty to (0, 0)")
time.sleep(1)
print("")
print("napisz gdzie teraz idziesz z małych liter z miejsc, które zostały")
kierunek2 = input()
if kierunek2 == "prawo":
    while x <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x + 1
if kierunek2 == "lewo":
    while x >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x - 1

if kierunek2 == "góra":
    while y <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y + 1

if kierunek2 == "dół":
    while y >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y - 1
time.sleep(0.5)

print("gratulację, zdobyłeś drugą beczkę")

time.sleep(0.5)
print("wracamy")
time.sleep(2)
print("teleportacja")

time.sleep(0.2)
print(".")
time.sleep(0.2)
print("..")
time.sleep(0.2)
print("...")
time.sleep(0.2)
print("....")
time.sleep(0.2)
print(".....")
time.sleep(0.2)
print("......")
time.sleep(0.2)
print(".......")
time.sleep(0.2)
print("........")
time.sleep(0.2)
print(".........")
time.sleep(0.2)
print("..........")
time.sleep(1)
x = 0
y = 0
print("twoje kordynaty to (0, 0)")
time.sleep(1)
print("")
print("napisz gdzie teraz idziesz z małych liter z miejsc, które zostały")
kierunek2 = input()
if kierunek2 == "prawo":
    while x <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x + 1
if kierunek2 == "lewo":
    while x >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x - 1

if kierunek2 == "góra":
    while y <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y + 1

if kierunek2 == "dół":
    while y >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y - 1
time.sleep(0.5)

print("gratulację, zdobyłeś trzecią beczkę")

time.sleep(0.5)
print("wracamy")
time.sleep(2)
print("teleportacja")

time.sleep(0.2)
print(".")
time.sleep(0.2)
print("..")
time.sleep(0.2)
print("...")
time.sleep(0.2)
print("....")
time.sleep(0.2)
print(".....")
time.sleep(0.2)
print("......")
time.sleep(0.2)
print(".......")
time.sleep(0.2)
print("........")
time.sleep(0.2)
print(".........")
time.sleep(0.2)
print("..........")
time.sleep(1)
x = 0
y = 0
print("twoje kordynaty to (0, 0)")
time.sleep(1)
print("")
print("napisz gdzie teraz idziesz z małych liter z miejsc, które zostały")
kierunek2 = input()
if kierunek2 == "prawo":
    while x <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x + 1
if kierunek2 == "lewo":
    while x >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        x = x - 1

if kierunek2 == "góra":
    while y <= 49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y + 1

if kierunek2 == "dół":
    while y >= -49:
        print("(", x, ", ", y, ")")
        time.sleep(0.3)
        y = y - 1
time.sleep(0.5)

print("gratulację, zdobyłeś czwartą beczkę")
print("wracamy")
time.sleep(4)
print("")
print("przez przypadek poszedłem nie w tą stronę")
time.sleep(2)

if x != 0:
    if x > 0:
        x = 50
    if x < 0:
        x = -50
if y != 0:
    if y > 0:
        y = 50
    if y < 0:
        y = -50
print("")

print("(", x, ", ", y, ")")
time.sleep(2)
print("na szczęście zobaczyłęm te scianę, przez to użyłęm teleportacji")
time.sleep(2)
print("teleportacja")

time.sleep(0.2)
print(".")
time.sleep(0.2)
print("..")
time.sleep(0.2)
print("...")
time.sleep(0.2)
print("....")
time.sleep(0.2)
print(".....")
time.sleep(0.2)
print("......")
time.sleep(0.2)
print(".......")
time.sleep(0.2)
print("........")
time.sleep(0.2)
print(".........")
time.sleep(0.2)
print("..........")
time.sleep(1)
x = 0
y = 0
print("twoje kordynaty to (0, 0)")
print("-----------------------------------------")
time.sleep(3)
print("gratulację, wygrałeś")
print("-----------------------------------------")
time.sleep(3)
print("to byłą wyprawa robota")
print("-----------------------------------------")
time.sleep(3)
print("rozpoczęłeś pozycją (0, 0) a zakończyłeś (0, 0)")
print("-----------------------------------------")
time.sleep(3)
print("pokonałeś 196 kroków i przebyłeś 4 teleportacje")
print("-----------------------------------------")
time.sleep(3)
print("przeszkody cie nie pokonały")
print("-----------------------------------------")
time.sleep(3)
print("zdobyłeś wszystkie możliwe do zdobycia soki. przez to wygrałeś")
print("-----------------------------------------")
time.sleep(3)
print("twój wynik to:", int(random.uniform(800, 1000)), "/1000")
