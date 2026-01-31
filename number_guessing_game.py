import random

# Generate a random number between 1 and 100
number = random.randint(1, 100)

attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print("Try to guess it.")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > number:
        print("Too High! Try again.")
    elif guess < number:
        print("Too Low! Try again.")
    else:
        print("Congratulations!")
        print(f"You guessed the number in {attempts} attempts.")
        break