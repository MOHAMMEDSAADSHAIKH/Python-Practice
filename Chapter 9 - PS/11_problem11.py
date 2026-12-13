with open("old.txt","r") as f:
    content = f.read()

with open("update_old.txt","w") as f:
    f.write(content)