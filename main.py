import random

FILE_TEXT = "file.txt"


def save(user_input):
    with open(FILE_TEXT, "w") as file:
        file.write(user_input)


def delete():

    with open(FILE_TEXT, "r") as file:
        content = file.read()
        if content == "":
            print("Nothing to delete!")
        else:
            print("History deleted!")


def show():
    try:
        with open(FILE_TEXT, "r") as file:
            content = file.read()
            if content:
                print(content)
            else:
                print("No history found!")
    except FileNotFoundError:
        print("No history found!")


def main():

    userInput = input(
        "Welcome to the game, enter a command such as show,delete or say 'play' for the game! "
    )

    if userInput == "play":

        easy_words = ["apple", "train", "tiger", "money", "india"]
        med_words = ["python", "javascript", "mop", "monkey", "planet"]
        hard_words = ["Ronaldo", "Messi", "Gojo", "Toji", "mercury"]

        level = input("Enter difficulty: ").lower()

        if level == "easy":
            secret = random.choice(easy_words)
        elif level == "medium":
            secret = random.choice(med_words)
        elif level == "hard":
            secret = random.choice(hard_words)
        else:
            print("Invalid choice, defaulting to easy")
            secret = random.choice(easy_words)

        display = "_" * len(secret)
        max_attempts = 6
        attempts = 0
        guessed_letters = set()

        print(f"\nGuess the secret password! It's {len(secret)} letters long.")
        print("Current: ", display)

        while attempts < max_attempts and "_" in display:
            guess = input("Enter a letter: ").strip().lower()
            
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue
            
            if guess in guessed_letters:
                print("You already guessed that letter.")
                continue
            
            guessed_letters.add(guess)
            
            if guess in secret.lower():
                for i in range(len(secret)):
                    if secret.lower()[i] == guess:
                        display = display[:i] + secret[i] + display[i+1:]
                print("Correct! Current: ", display)
            else:
                attempts += 1
                print(f"Wrong! {max_attempts - attempts} attempts left.")
                print("Current: ", display)

        if "_" not in display:
            print("You won! The word was:", secret)
        else:
            print("You lost! The word was:", secret)

    if userInput != "play":
        if userInput == "show":
            show()
        elif userInput == "delete":
            delete()

    if userInput == "exit":
        save(guess)
        print("Game over!")


main()
