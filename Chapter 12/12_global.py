# a = 90 # this is a global variable which is written outside of any function whether it is written on the top or at the bottom of the function that is totaly dependent on us
# def fun():
#     global a # refers to a global variable in this case 'a' and change the value of the global variable
#     a = 10  # in this a is a local variable present inside the function 'fun()'
#     print(a)
# fun() # calling the function 'fun()'
# print(a) # printing the global variable's value


b = 100
def fun():
    global b
    b = 12313
    print(b)
fun()
print(b)