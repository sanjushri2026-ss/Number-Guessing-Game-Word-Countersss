
import random
import re

# -------------------------------
# NUMBER GUESSING GAME
# -------------------------------

def guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("Guess a number between 1 and 100.")
    print("You have 10 attempts!")

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                score = (max_attempts - attempts + 1) * 10

                print("\nCongratulations! You guessed correctly!")
                print("Number:", secret_number)
                print("Attempts:", attempts)
                print("Your score:", score)
                return

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            print("Attempts remaining:", max_attempts - attempts)

        except ValueError:
            print("Invalid input! Enter a valid number.")

    print("\nGame Over!")
    print("The correct number was:", secret_number)
    print("Your score: 0")


# -------------------------------
# WORD COUNTER
# -------------------------------

def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter the text file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = re.findall(r"\b[\w']+\b", text.lower())

        if not words:
            print("The file is empty or contains no words.")
            return

        word_frequency = {}

        for word in words:
            word_frequency[word] = word_frequency.get(word, 0) + 1

        sorted_words = sorted(
            word_frequency.items(),
            key=lambda item: item[1],
            reverse=True
        )

        print("\nTotal words:", len(words))
        print("Unique words:", len(word_frequency))

        print("\nMost Common Words:")

        for word, count in sorted_words[:10]:
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found! Please check the filename.")

    except OSError:
        print("Unable to read the file.")


# -------------------------------
# MAIN MENU
# -------------------------------

while True:

    print("\n========== PYTHON PROJECT ==========")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        guessing_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
    
