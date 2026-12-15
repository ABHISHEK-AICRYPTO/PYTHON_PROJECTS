import random

secret_number = random.randint(1,100)
#print(secret_number)
i=0
steps = 5
MIN_NUM = 1
MAX_NUM = 100
won = False
while i < steps:
    
    try:
        guess = int(input("guess number between 1 to 100 : "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if guess < MIN_NUM or guess > MAX_NUM:
            print(f"Out of range! Please enter a number between {MIN_NUM} and {MAX_NUM}.")
            continue
    
    if guess > secret_number :
        print("Too high!")
    elif guess < secret_number :
        print("Too low!")
    else:
        print(f"Congratulations,You win.The num is:{secret_number}")
        won = True
        break
    i=i+1
    
if not won:
    print(f"Time up !.\nThe num is:{secret_number}")







