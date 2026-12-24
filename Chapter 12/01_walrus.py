# if (n:= len([1,2,3,4,5,6])) > 3:
#     print(f"List is too long ({n} elemnts present in this particular list <= 3 list items expected)")


# if (n:= len([1,2,3,4,5,6,7,8,10])) > 3:
#     print(f"List is too long it contains {n} elements the elemnts no. should have been <= 3")

if (n:= len([1,2,3,4,5,3]))<=3:
    print(f"List items are less than or equal to 3")
else:
    print(f"List items are more than 3")