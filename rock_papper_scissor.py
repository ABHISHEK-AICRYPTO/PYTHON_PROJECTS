import random

ROCK= "r"
PAPER ="p"
SCISSORS ="s"

emojis  ={

    "r":"🗿",
    "p":"📃",
    "s":"✂️"
}

choices = tuple(emojis.keys())

def is_win(user_choice,comp):
    
    
    if ((user_choice == ROCK and comp == SCISSORS) 
    or (user_choice == PAPER and comp == ROCK)
    or (user_choice == SCISSORS and comp == PAPER)):
        
        return True
    return False
    

def play_game():
    while True:

        user_choice = input("Rock, Papper, Scissor ? you choose[r/p/s]: ").lower()
        if user_choice not in choices:
            print("Invalid choice!")
            continue
        else:
            comp = random.choice(choices)
            print(f"Computer chose: {comp} {emojis[comp]}")
            print(f"you chose {user_choice} {emojis[user_choice]}")

        if user_choice == comp:
                print("Tie")

        elif is_win(user_choice,comp):
            print(f"you win {emojis[user_choice]}")
        else:
            print (f"you lost! {emojis[comp]}")
            
        x = input("continue (y/n):").lower()
        if x !="y":
            break
if __name__=="__main__":
    play_game()

    
