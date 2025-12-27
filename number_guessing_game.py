import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0
max_attempts = 5

print("🎯 Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess it.\n")

while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == secret_number:
        print(f"🎉 Congratulations! You guessed the number in {attempts} attempts.")
        break
    elif guess < secret_number:
        print("📉 Too low! Try again.")
    else:
        print("📈 Too high! Try again.")

    print(f"Remaining attempts: {max_attempts - attempts}\n")

if attempts == max_attempts and guess != secret_number:
    print("❌ Game Over!")
    print(f"The correct number was: {secret_number}")
