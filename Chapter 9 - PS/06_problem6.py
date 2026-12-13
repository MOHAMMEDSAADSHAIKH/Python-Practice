# with open("log.txt","r") as f:
#     content = f.read()
# if ("python" in content):
#     print("YES python is present in content of the log.txt")
# else:
#     print("NO python is not present in content of the log.txt")


with open("log.txt") as f:
    content = f.read()
if ("python" in content):
    print("YES, python is present in the log file")
else:
    print("No, python is not present in the log file")