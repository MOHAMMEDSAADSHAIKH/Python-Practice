# mylist = [1,2,3,4,5]

# squaredlist = []
# for item in mylist:
#     squaredlist.append(item * item)
# print(squaredlist)

# mylist = [1,2,3,4,5,6,112]
# squaredlist = []
# for item in mylist:
#     squaredlist.append(item * item)
# print(squaredlist)

# mylist = [1231,3144,1441234]
# # squaredlist = []
# # for item in mylist:
# #     squaredlist.append(item * item)
# squaredlist = [item * item for item in mylist]
# print(squaredlist)

# print("Usinf Normal Method!")
# mylist = [1,2,3,4,5]
# squaredlist = []
# for item in mylist:
#     squaredlist.append(item * item)
# print(squaredlist)

# print("Using List Comprehension Method")
# mylist = [1,2,3,4,5]
# squaredlist = [item * item for item in mylist]
# print(squaredlist)


mylist = [1,2,3,5,4]
squaredlist = []
for item in mylist:
    squaredlist.append(item * item)
print(squaredlist)
print("Normal Method!")

mylist = [1,2,3,5,4]
squaredlist = [item * item for item in mylist]
print(squaredlist)
print("Done By List Comprehension Method!")