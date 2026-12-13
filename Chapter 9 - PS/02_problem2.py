# import random

# def game():
#     print("You are playing a game...")
#     score = random.randint(1,300)
#     with open("highscore.txt") as f:
#         highscore = f.read()
#         if(highscore!= ""):
#             highscore = int(highscore)
#         else:
#             highscore = 0

#     print(f"Your Score {score}")
#     if(score>highscore):
#         with open("highscore.txt","w") as f:
#             f.write(str(score))

#     return(score)
# game()


# import random

# def game():
#     print("You are playing a game...")
#     score = random.randint(1,800)
#     with open("highscore.txt") as f:
#         highscore = f.read()
#         if (highscore != ""):
#             highscore = int(highscore)
#         else:
#             highscore = 0

#     print(f"Your Score {score}")
#     if(score>highscore):
#         with open("highscore.txt","w") as f:
#             f.write(str(score))

#     return(score)
# game()


# import random

# def game():
#     print("You are playing a game...")
#     score = random.randint(1,1000)
#     with open("highscore.txt","r") as f:
#         highscore = f.read()
#         if (highscore!= ""):
#             highscore = int(highscore)
#         else:
#             highscore = 0

#     print(f"Your Score {score}")
#     if (score>highscore):
#         with open("highscore.txt","w") as f:
#             # score += highscore
#             f.write(str(score))
#     return score
# game()

import random

def game():
    print("You are playing a game...")
    score  = random.randint(1,100)
    with open("highscore.txt","r") as f:
        highscore = f.read()
        if(highscore!= ""):
            highscore = int(highscore)
        else:
            highscore = 0

    print(f"Your Score Is : {score}")
    if(score>highscore):
        with open("highscore.txt","w") as f:
            f.write(str(score))
    return score
game()

with open("poem.txt","r") as f:
    content = f.read()
    if("twinkle" in content):
        print("The Word twinkle Is present In The Content")
    else:
        print("The Word Twinkle Is Not Present In The Content") 