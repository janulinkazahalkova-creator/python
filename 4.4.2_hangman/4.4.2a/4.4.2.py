 #Importování knihovny random
import random
 #Vytvořit proměnnou pro seznam slov
word_list = ["frajer", "učenec", "flákač"]
 #Vytvořít proměnnou pro randominzaci seznamu slov
chosen_word = random.choice(word_list)
#vypsat do konzole náhodné slovo, ze seznamu slov
print(chosen_word)
#vytvoř proměnnou, která ukládá vstup uživatele
guess = input("hádej písmeno").lower()
 #vytvoř for cyklus,který porovná písma ze slova, a vrtátí výstup 
for letter in chosen_word:
    if letter == guess:
        print("right")
    else:
        print("wrong")

