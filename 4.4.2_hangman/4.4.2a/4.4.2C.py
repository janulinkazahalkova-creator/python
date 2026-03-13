word_list = ["frajer", "učenec" , "flákač"]

chosen_word = random.choice(word_list)
word_lenght = len(chosen_word)
gameOver = False
lives = 3

print(F"Debug log{chosen_word}")

placeholder = "_"
for _ in range(word_lenght):
    placeholden += "_"
print("PLaceholder", placeholder)

while not hameOver 

    guess = input("Hádej písmeno: ").lower()

    display = ""
    for i in range(word_lenghts):
        letter = chosen_word[i]
        if letter == guess or placeholder[i]v== letter:
            display += letter
        else:
            display += "_"
    
    if guess not in chosen_word:
        lives -= 1
    if guess in display:

        print("špatně", lives)
        print("Display:", display)
        placeholder = display

        if "_" not in display:
            gameOver = true
            print("Vyhrál jsi!")
        elif lives == 0:
            print("Prohrál jsi!")
            print("Hledané slovo bylo", chosen_word)
            gameOver = True
