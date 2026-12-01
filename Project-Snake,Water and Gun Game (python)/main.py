'''
1 for Snake
-1 for Water
0 for Gun
'''
import random 
computer= random.choice([-1,0,1])
youstr=(input("Enter your choice :"))
youDict={"S":1, "W":-1, "G":0}
reverseDict={1:"Snake",-1:"Water",0:"Gun"}

you= youDict[youstr]

print(f"You chose {reverseDict[you]} \n Computer chose {reverseDict[computer]}")

if (computer==you):
    print("Draw")

else:  
    if (computer==-1 and you==1):
        print("You Win")
    elif (computer==-1 and you==0):
        print("You Lose")

    elif (computer==0 and you==1):
            print("You Lose")
    elif (computer==0 and you==-1):
        print("You Win")

    elif (computer==1 and you==0):
        print("You Lose")
    elif (computer==1 and you==-1):
        print("You Win")

    else:
        print("Something Went Wrong")
