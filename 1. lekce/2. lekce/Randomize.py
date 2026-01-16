import random
import muj_modul

cislo = random.randit(1,10)
print(cislo)
print(muj_modul.moje_cislo)

# Napiš script, který bude simulovat hod klostkou
hod_kostkou = random.randit(1,6)
print(f"Hod kostkou: {hod_kostkou}")

# Seznamy a indexace
ovoce = ["Jablko", "Hruška", "Banán"]
print(ovoce[0])
print(ovoce[-1])
print(ovoce[1])
ovoce[1] = "Meloun"
print(ovoce[1])
ovoce.append("Merunka")
print(ovoce[-1])
print(random.choice(ovoce))

#Vnořenné seznamy
ovoce = ["jahody", "Nektarinky","Jablka", "Hrozny"]
zelenina = ["Špenát", "kedlubny","rajčata", "celer"]
vnořeny_seznam = [ovoce, zelenina]
print(vnoreny_seznam[0][1])
#vypis pomopci vnorenych seznamu 1. jablka 2. rajcata
print(vnoreny_seznam[0][2])
print(vnoreny_seznam[1][2])