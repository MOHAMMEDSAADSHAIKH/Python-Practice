# class Demo:
#     a = 4
# o = Demo()
# print(o.a) #prints the class attribute because intance attribute is not present
# o.a = 0 #instance attribute is set
# print(o.a)#prints the instance attribute because instance attribute is present
# print(Demo.a)


class Demo:
    a = 10
o = Demo()
print(o.a)
o.a = 1111
print(o.a)
print(Demo.a)