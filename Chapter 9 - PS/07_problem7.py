# with open("log.txt") as f:
#     lines = f.readlines()

# lineno = 1
# for line in lines:
#     if("python" in line):
#         print(f"Yes, pyhton is present. Line No: {lineno}")
#         break
#     lineno += 1
# else:
#         print("No,python is not present")


# with open("log.txt") as f:
#     lines = f.readlines()

# lineno = 1
# for line in lines:
#     if("python" in line):
#         print(f"Yes,it is present in line of log.txt file. In Line No: {lineno}")
#         break
#     lineno += 1
# else:
#     print("No,python is not present in log.txt file")


with open("log.txt","r") as f:
    lines = f.readlines()

lineno = 1
for line in lines:
    if("python" in line):
        print(f"Yes, python is present in lines of log.txt. In line no : {lineno}")
        break
    lineno += 1
else:
    print("No, python is not present in lines of log.txt")