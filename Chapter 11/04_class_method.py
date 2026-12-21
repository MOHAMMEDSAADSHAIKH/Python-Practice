# class Employee:
#     a = 1
    
#     def show(self):
#         print(f"The Value Of a is {self.a}")

# e = Employee()
# e.a = 90
# e.show()

class Employee_A:
    a = 1
    @classmethod
    def show(cls):
        print(f"The Value of a through class method is : {cls.a}")

e1 = Employee_A()
e1.a = 100
e1.show()