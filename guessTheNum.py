import random
randomNum = random.randint(1, 100)
userNum = int(input("Enter a number between 1 and 100: "))
while userNum != randomNum:
    if userNum < 1 or userNum > 100:
        print("Invalid input!")
    elif (userNum > randomNum):
        print("Too high!")
    else:
        print("Too low!")
    userNum = int(input("Enter a number between 1 and 100: "))

print("You got it! The number was", randomNum)