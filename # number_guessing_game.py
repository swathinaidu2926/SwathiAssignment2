import random

while True:
    secret_number = random.randint(1, 100)
    attempts = 7
    guessed = False

    print("\n=== NUMBER GUESSING GAME ===")
    print("Guess a number between 1 and 100")
    print("You have 7 attempts")

    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100")
                continue

            attempts -= 1

            if guess == secret_number:
                print("Congratulations! You guessed the number.")
                print("Attempts used:", 7 - attempts)
                guessed = True
                break
            elif guess < secret_number:
                print("Too low!")
            else:
                print("Too high!")

            print("Attempts remaining:", attempts)

        except ValueError:
            print("Invalid input")

    if not guessed:
        print("Game Over! The number was:", secret_number)

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thank you for playing!")
        break