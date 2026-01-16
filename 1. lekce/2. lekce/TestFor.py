otazky= [
    ("G-dur má kolik křížků?", "1"),
    ("Kytara má kolik strun?", "6")
    ]
body = 0
odpovedPocet = 0
for otazka,spravna in otazky:
    print(otazka)
    odpoved = input()
    if odpoved == spravna:
        print("Spravně")
        body += 1
        odpovedPocet +=1
    else:
        print("spatně")
        odpovedPocet += 1
input(f"Jsi na konci testu, ziskal jsi {body} bodů z {odpovedPocet} otázek.")
