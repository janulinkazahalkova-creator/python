import random

kamen = "kamen"

nuzky = "nuzky"

papir = "papir"

game_assets = [kamen, papir, nuzky]
while True:

    computer_choice = random.randint(0,2)
    user_choice = int(input("0 = kamen, 1 = papir, 2 = nuzky"))
    if user_choice < 0 or user_choice > 2:
        print("spatny výběr - prohral jsi")
    else:
        print (f"hráč vybral: {game_assets[user_choice]}")
        print(f"tah počítače: {game_assets[computer_choice]}")

        if user_choice == computer_choice:
            print("remíza")
        elif user_choice == 0 and computer_choice == 1:
            print("prohra")
        elif user_choice == 1 and computer_choice == 2:
            print("prohra")
        elif user_choice == 2 and computer_choice == 1:
            print("výhra")
            body += 1
        elif user_choice == 1 and computer_choice == 0:
            print("výhra")
            body += 1
        elif user_choice == 2 and computer_choice == 0:
            print("prohra")
        elif user_choice == 0 and computer_choice == 2:
            print("výhra")
            body += 1
    print(f"počet bodů {body}")