import random

words=["horizontechx","python","java","c++","computer"]
secret_word=random.choice(words)
guessed_letter=[]
incorrect_guesses=0
max_guesses=6

#Game loop
while incorrect_guesses<max_guesses:

    display_word=""
    for letter in secret_word:
        if letter in guessed_letter:
            display_word+=letter+" "
        else:
            display_word+="_"
    print("\nword:",display_word)

    if "_" not in display_word:
        print("Congratulatons! You guessed the word",secret_word)
        break
    guess=input("Guess a letter:").lower()

    if len(guess)!=1:
        print("Please enter valid one letter:")
        continue 

    if guess in guessed_letter:
        print("You already guessed that letter")
        continue

    guessed_letter.append(guess)
    if guess in secret_word:
        print("Correct!")
    else:
        incorrect_guesses+=1
        print("wrong!")
        print("Remaining chances:",max_guesses-incorrect_guesses)
    if incorrect_guesses==max_guesses:
        print("\n Game Over!")
        print("The secret word was:",secret_word)


