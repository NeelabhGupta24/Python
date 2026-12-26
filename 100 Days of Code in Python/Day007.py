from wonderwords import RandomWord
random_word_class = RandomWord()
word = random_word_class.word()
guesses = []
correct_guesses = []
for letter in word:
    print("_ ",end="")
letters_to_guess = len(word)
chances = 6
while chances!=0:
    if letters_to_guess == 0:
        print("You Won")
        break
    else:
        display = ""
        guess = input(f"\nguess a letter ({chances} chances left) : ")
        guesses.append(guess)
        if guess in word:
            correct_guesses.append(guess)
            letters_to_guess-=1
        else:
            chances-=1
        for letter in word:
            if letter in correct_guesses:
                display+= f"{letter} "
            else:
                display += "_ "
        print(display)
if chances==0 and letters_to_guess!=0:
    print(f"You Lost!, the word was {word}")