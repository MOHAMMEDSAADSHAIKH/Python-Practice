# with open("file.txt") as f:
#     content1 = f.read()

# with open("poem.txt") as f:
#     content2 = f.read()

# if(content1 == content2):
#     print("yes the content of these files are identical")
# else:
#     print("no the content of these files are not identical")


with open("file.txt") as f:
    content1 = f.read()
with open("poem.txt") as f:
    content2 = f.read()

if(content1 == content2):
    print("yes the content of these files are identical")
else:
    print("no the content of these files are not identical")