# import random
# n = random.randint(1,100)
# a = -1
# g = 0
# while(a!=n):
#     g += 1
#     a = int(input("Guess The Number: "))
#     if(a>n):
#         print("Lower Number Please")
#     else:
#         print("Higher Number Please")

# print(f"You have guessed the correct number {n} in {g} g")


# import random
# n = random.randint(1,100)
# a = -1 
# g = 0
# while(a!=n):
#     g += 1
#     a = int(input("Enter The Number: "))
#     if(a>n):
#         print("Lower Number Please!")
#     else:
#         print("Higher Number Please!")
# print(f"You have guessed the number {n} correctly in {g} g")


# import random
# n = random.randint(1,100)
# a = -1
# g = 1
# while(a!=n):
#     a = int(input("Enter The Number: "))

#     if(a>n):
#         print("Lower Number Please")
#         g += 1

#     elif(a<n):
#         print("Higher Number Please")
#         g += 1
# print(f"You have guessed the correct number {n} in {g} attempts")

import random
n = random.randint(1,100)
guesses = 1
a = -1
while(a!=n):
    a = int(input("Enter The Number: "))
    if(a>n):
        print("Lower Number Please")
        guesses += 1

    elif(a<n):
        print("Higher Number Please")
        guesses += 1

print(f"You Have Guessed The Correct Number {n} in {guesses} attempts")