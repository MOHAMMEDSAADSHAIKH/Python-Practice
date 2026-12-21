# class Employee:
#     a = 1

#     @classmethod
#     def show(cls):
#         print(f"The class attribute of a is {cls.a}")

#     @property
#     def name(self):
#         return f"{self.fname}  {self.lname}"

#     @name.setter
#     def name (self,value):
#         self.fname = value.split(" ")[0]
#         self.lname = value.split(" ")[1]

# e = Employee()
# e.a = 100

# e.name = "Saad Shaikh"
# print(e.fname,e.lname)

# e.show()


# class Employee:
#     a = 100

#     @classmethod
#     def show(cls):
#         print(f"The Value Of a Is : {cls.a}")

#     @property
#     def name(self):
#         return f"{self.fname} {self.lname}"

#     @name.setter
#     def name (self,value):
#         self.fname = value.split(" ")[0]
#         self.lname = value.split(" ")[1]
# e = Employee()
# e.a = 10000
# e.name = "Mohammed Saad Shaikh"
# print(e.fname,e.lname)
# e.show()


# class Employee:
#     a = 100

#     @classmethod
#     def show(cls):
#         print(f"The value of a is {cls.a}")

#     @property
#     def show_name(self):
#         return f"{self.fshow_name}  {self.lshow_name}"

#     @show_name.setter
#     def show_name(self,value):
#         self.fshow_name = value.split(" ")[0]
#         self.lshow_name = value.split(" ")[1]

# e = Employee()
# e.a = 123123
# e.show()
# e.show_name = "Saad Shaikh"
# print(e.fshow_name,e.lshow_name)



# class Employee:
#     a = 90123

#     @classmethod
#     def show(cls):
#         print(f"The Value Of a Is : {cls.a}")

#     @property
#     def show_name(self):
#         return f"{self.fshow_name} {self.lshow_name}"

#     @show_name.setter
#     def show_name(self,value):
#         self.fshow_name = value.split(" ")[0]
#         self.lshow_name = value.split(" ")[1]

# e = Employee()
# e.a = 12313131331
# e.show()
# e.show_name("Saad Shaikh")
# print(e.fshow_name,e.lshow_name)


class Employee:
    a = 1231

    @classmethod
    def __init__(cls):
        print(f"The Value Of A is : {cls.a}")

    @property
    def name(self):
        return f"{self.fname}  {self.lname}"

    @name.setter
    def name(self,value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]
e = Employee()
e.a = 123111111
# e.show()
e.name = "Saad Shaikh"
print(e.fname,e.lname)
