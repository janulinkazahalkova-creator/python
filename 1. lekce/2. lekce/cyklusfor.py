#Cyklusfor
for pozdrav in range(5):
    print("ahoj")

for pozdrav in range(5):
    print(f"Číslo:{pozdrav}")

#pole
ovoce = ["Jablko", "hruška" , "Třešen"]
print(ovoce[1])

#Cyklus for & pole

for kus in ovoce:
    print(f"mam rad: {kus}")

# N-tice

student = ("Anna", 17)
print(student[0])
print(student[1])

#N-tice & poloe

studenti = [("Jan", 15, "Praha"),("Jana", 16, "Beroun"), ("Anežka" ,18, "Přesletice")]
for jmeno, vek, mesto in studenti:
    print(f"Jmeno {jmeno}, Věk {vek}, pochazi z {mesto}")