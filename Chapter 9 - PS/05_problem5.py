# words = ["Donkey","Ganda","Andha"]

# with open ("file.txt","r") as f:
#     content = f.read()

# for word in words:
#     content = content.replace(word,"#" * len(word))

# with open("file.txt","w") as f:
#     f.write(content)

# words = ["Donkey","Anda","Ganda"]

# with open("file.txt") as f:
#     content = f.read()

# for word in words:
#     contentNew = content.replace(words,"*" * len(words))

# with open("file.txt" , "w")  as f:
#     f.write(content)


# words = ["Donkey","Anda","Ganda"]
# with open ("file.txt") as f:
#     content = f.read()

# for word in words:
#     content = content.replace(word,"*" * len(word)) 
# with open("file.txt","w") as f:
#     f.write(content)


words = ["Donkey","Anda","Ganda","Manda"]
with open("file.txt") as f:
    content = f.read()
for word in words:
    content = content.replace(word,"#" * len(word))
with open("file.txt","w") as f:
    f.write(content)