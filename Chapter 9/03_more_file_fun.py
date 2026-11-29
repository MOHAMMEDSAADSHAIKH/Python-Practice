# f = open("file.txt")
# data = f.readlines()
# print(data,type(data))



# f = open("sample_file2.txt")
# lines = f.readlines()
# print(lines,type(lines))


# f = open("sample_file2.txt")

# line1 = f.readline()
# print(line1,type(line1))


# line2 = f.readline()
# print(line2,type(line2))


# line3 = f.readline()
# print(line3,type(line3))


# line4 = f.readline()
# print(line4,type(line4))


# f.close()

# f = open("sample_file2.txt")
# lines = f.readlines()
# print(lines,type(lines))
# f.close()

# f = open("sample_file2.txt")

# line1 = f.readline()
# print(line1,type(line1))

# line2 = f.readline()
# print(line2,type(line2))

# line3 = f.readline()
# print(line3,type(line3))

# line4 = f.readline()
# print(line4,type(line4))

# f.close()
# f = open("sample_file2.txt")
# line = f.readline()
# while(line != ""):
#     print(line)
#     line = f.readline()
# f.close()

f = open("file.txt")
lines = f.readlines()
print(lines,type(lines))
f.close()

f = open("file.txt")

line1 = f.readline()
print(line1,type(line1))

line2 = f.readline()
print(line2,type(line2))

line3 = f.readline()
print(line3,type(line3))

f.close()

str = "Hi I'am the thrid sample txt file!"
f = open("sample_file3","w")
f.write(str)
f.close()
