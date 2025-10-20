def main():
    word_to_guess = "python"
    guessed = set()
    attempts = 6

    while attempts > 0:
        display = "".join([c if c in guessed else "_" for c in word_to_guess])
        print(f"Word: {display}")
        guess = input("Guess a letter: ").lower()

        if guess in word_to_guess:
            guessed.add(guess)
            if all(c in guessed for c in word_to_guess):
                print("Congratulations! You won!")
                break
        else:
            attempts -= 1
            print(f"Wrong! Attempts left: {attempts}")

    else:
        print(f"Game over! The word was {word_to_guess}")

if __name__ == "__main__":
    main()
