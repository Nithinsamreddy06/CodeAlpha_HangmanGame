import random

def load_words(filename):
    with open(filename, 'r') as file:
        words = file.read().splitlines()
    return words

def get_random_word(words):
    return random.choice(words).lower()

def display_word(word, guessed_letters):
    return " ".join([c if c in guessed_letters else "_" for c in word])

def main():
    words = load_words('words.txt')
    word_to_guess = get_random_word(words)
    guessed_letters = set()
    attempts = 6
    print("Welcome to Hangman! Guess the word letter by letter.")

    while attempts > 0:
        print("\nWord:", display_word(word_to_guess, guessed_letters))
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.add(guess)

        if guess in word_to_guess:
            print("Good guess!")
            if all(c in guessed_letters for c in word_to_guess):
                print(f"Congratulations! The word was '{word_to_guess}'. You won!")
                break
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

    else:
        print(f"Game over! The word was '{word_to_guess}'.")

if __name__ == "__main__":
    main()
