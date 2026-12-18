import random
def comp_test():
    high = 10
    low =1
    feedback =""
    try:
        num = int(input("enter number between 1 to 10 :"))
    except ValueError:
        print("Please enter a valid number.")
        return
    comp=None
    while feedback != "c":
        if low != high:
            comp = random.randint(low,high)
        else:
            comp = low
  
        feedback = input(f"feedback, Is number ( {comp} ) high(h) or low(l) or correct(c).: ").lower()
        if feedback == "h":
            high = comp-1
        elif feedback == "l":
            low = comp+1
            
        elif feedback not in ( "c","l", "h"):
            print("please give correct info.")
        
    print(f"computer guess num {comp} correctly (your number: {num})")
    

if __name__=="__main__":
    comp_test()