# f = open("poem.txt")
# content = f.read()
# if("twinkle" in content):
#     print("The Word Twinkle Is Present In The Content")
# else:
#     print("The Word Twinkle Is Not Present In The Content")

f = open("poem.txt")
content = f.read()
if("twinkle" in content):
    print("The Word Twinkle Is Present In The Content")
else:
    print("The Word Twinkle Is Not Present In The Content")
f.close()