import random

def gameWin(comp,you):
    if comp==you:
        return None
    elif comp=="S":
        if you == "W":
            return False
        elif you =="G":
            return True
    elif comp=="W":
        if you == "S":
            return True
        elif you == "G":
            return False
    else:
        if you == "S":
            return False
        else:
            return True
        
print("Computer Turn: Snake(s) Water(w) or Gun(g)?")

randNo=random.randint(1,3)
if(randNo==1):
    comp="S"
if(randNo==2):
    comp="W"
if(randNo==3):
    comp="G"
you=input("Your Turn: Snake(s) Water(w) or Gun(g)?")

result= gameWin(comp,you)

print(f"Computer selected {comp}")
print(f"you selected {you}")

if result==None:
    print("Game is tie")
elif result == True:
    print("You win the game")
else:
    print("You loose the game")