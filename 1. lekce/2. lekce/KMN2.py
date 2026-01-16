import random

kamen = "kamen"

nuzky = "nuzky"

papir = "papir"

vyhra = 0

prohra = 0

celkem = 0
while True:
    game_assets = [kamen, papir, nuzky]
    computer_choice = random.randint(0,2)
    user_choice = int(input("Co si vybereš? Napiš 0 = kamen, 1 = papir, 2 = nuzky: "))
    if user_choice < 0 or user_choice > 2:
        print("spatny výběr - prohral jsi")
    else:
        print (f"hráč vybral: {game_assets[user_choice]}")
        print(f"tah počítače: {game_assets[computer_choice]}")

        if user_choice == computer_choice:
            print("remíza")
            celkem += 1
        elif user_choice == 0 and computer_choice == 1:
            print("prohra")
            prohra += 1
            celkem += 1
        elif user_choice == 1 and computer_choice == 2:
            print("prohra")
            prohra += 1
            celkem += 1
        elif user_choice == 2 and computer_choice == 1:
            print("výhra")
            vyhra += 1
            celkem += 1
        elif user_choice == 1 and computer_choice == 0:
            print("výhra")
            vyhra += 1
            celkem += 1
        elif user_choice == 2 and computer_choice == 0:
            print("prohra")
            prohra += 1
            celkem += 1
        elif user_choice == 0 and computer_choice == 2:
            print("výhra")
            vyhra += 1
            celkem += 1
    print(f"Výhry: {vyhra}, Prohry: {prohra}, Celkem:{celkem}")
    uspesnost = (vyhra / celkem) * 100
    print(f"Procentuální uspěšnost výher: {uspesnost:.2F} %")