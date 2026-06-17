import random

print("Hi! This is a guess the number game. Please:")

low = int(input("Enter the lower bound: "))
high = int(input("Enter the upper bound: "))
randomNum = 0
userNum = 0
attempts = 1
isRunning = True

if low > high:
    print("The first number must not be greater than the second!")
    input("Press Enter to exit the game.")
else:
    randomNum = random.randint(low, high)
    print(f"Great, I guessed a number from {low} to {high}!")
    userNum = int(input("Try to guess it: "))

    while isRunning:
        if userNum > randomNum:
            userNum = int(input("Your number is bigger than mine: "))
            attempts += 1
        elif userNum < randomNum:
            userNum = int(input("Your number is less than mine: "))
            attempts += 1
        elif userNum == randomNum:
            print(f"Congratulations! You guessed right! My number was {randomNum}. You guessed it for {attempts} Attempts.")
            isRunning = False
            input("Press Enter to exit the game.")