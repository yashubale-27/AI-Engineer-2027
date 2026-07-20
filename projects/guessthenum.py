#number guessing game
secret_number = 7
guess = int(input("Guess the secret number between 1 and 10: "))
attempt = 1
while guess != secret_number:
    if guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Guess the secret number between 1 and 10: "))
    attempt += 1

print(f"Congratulations! You guessed the number in {attempt} attempts.")