# f = open("file.txt")
# data = f.read()
# print(data)
# f.close()


# f = open("file.txt")
# data = f.read()
# print(data)
# f.close()

# f = open("file.txt")
# data = f.read()
# print(data)
# f.close()

# print("Now we are using the write function of a file to write something in it")

# file = "This is a sample write file!"
# f = open("sample_write_file.txt","w")
# f.write(file)
# f.close()

# f = open("file.txt")
# data = f.read()
# print(data)
# f.close()

# str = "Hello Brother!"
# f = open("sample_file2.txt","w")
# f.write(str)
# f.close()

# str = "Hello Brother!"
# f = open ("sample_file2.txt","a")

# f.write(str)
# f.close()

# str = "This world is amazing!"
# f = open("sample_file4.txt","w")
# f.write(str)
# f.close


# str = "This world is amazing!"
# f = open("sample_file4.txt","a")
# f.write(str)
# f.close

# f = open("file.txt")
# data = f.readlines()
# print(data)
# f.close()


print("Normal Way To Open And Read A file:-")
f = open("sample_5.txt")
data = f.read()
print(data)
f.close()

print("Normal way to Open And Read A File With The with statement:-")

str = "this is the 5th sample text file!"
with open ("sample_5.txt") as f:
    print(f.read())
