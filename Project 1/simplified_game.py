import random
computer = random.choice([-1,0,1])
youstr = input("Enter Your Choice (s for Snake, w for Water, g for Gun): ").lower()
youDict = {"s" : 1,"w" : -1,"g" : 0}
ReverseDict = {1 : "Snake", -1 : "Water", 0 : "Gun"}

you = youDict[youstr]

print(f"You Chose : {ReverseDict[you]}\nComputer Chose: {ReverseDict[computer]}")

'''
if (computer == you):
     print("It's A Draw!")
else:
    if(computer == 1 and you == -1):
        print("You Lose!")
    elif(computer == -1 and you == 1):
        print("You Win!")
    elif(computer == 0 and you == 1):
        print("You Lose!")
    elif(computer == 1 and you == 0):
        print("You Win!")
    elif(computer == -1 and you == 0):
        print("You Lose!")
    elif(computer == 0 and you == -1):
        print("You Win!")
    else:
        print("Invalid")

According to math logic if (computer - you = 1 or -2 [You Win] and if (computer - you = -1 or 2 [You Lose]))
'''

if computer == you:
    print("It's A Draw!")
elif (computer - you) == -1 or (computer - you) == 2:
    print("You Lose!")
else:
    print("You Win!")