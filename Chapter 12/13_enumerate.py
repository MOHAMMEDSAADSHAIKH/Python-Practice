# l = [111,3102,311,412,532]
# index = 0  
# for item in l:
#     print(f"The item number in index {index} is {item}")
#     index += 1

# l = [1231,33223,4441,5551,1231]
# index = 0
# for item in l:
#     print(f"The item value present in index {index} is {item}")
#     index += 1


# l = [123,231,333,4454,55556,66676]
# # index = 0
# # for item in l:
# #     print(f"The Item Value In Index {index} Is {item}")
# #     index += 1
# for index, item in enumerate(l):
#     print(f"The Item Value At Index {index} is {item}")

# a = [1123,32113,44141,5555123,1131234]
# index = 0
# for item in a:
#     print(f"The Value Of Item In Index No. {index} Is {item}")
#     index += 1


# a = [123,3213,1414,114112,66465,87766]
# # index = 0
# # for item in a:
# #     print(f"The Value Of Item In Index No {index} Is {item}")
# #     index += 1

# for index, item in enumerate(a):
#     print(f"The Value Of Item Present At The Index No. {index} Is {item}")

# b = [1,2,3,4,5,6,7]
# for index,item in enumerate(b):
#     print(f"The Value Of Item Present At The Index No. {index} Is {item}")

c = [132,31312,33313,4441,3131,21]
print("Done By Using The Normal Method")
index = 0
for item in c:
    print(f"The Value Of Item Present At The Index No. {index} Is {item}")
    index += 1
print("Done By Using The Enumerate Function")
for index, item in enumerate(c):
    print(f"The Value Of Item Present At The Index No. {index} Is {item}")
