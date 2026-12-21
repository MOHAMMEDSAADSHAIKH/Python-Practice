# class Person:
#     def __init__(self,name):
#         self.name = name

#     def show_name(self):
#         print(f"The Name Is : {self.name}")

# class Student_A:
#     def __init__(self,course):
#         # super().__init__(name)
#         self.course = course
    
#     def show_course(self):
#         print(f"The Name Of The Course Is : {self.course}")

# class Student_B(Person,Student_A):
#     def __init__(self,name,course,year):
#         Person.__init__(self,name)
#         Student_A.__init__(self,course)
#         self.year = year

#     def show_year(self):
#         print(f"The Year Is : {self.year}")

# s2 = Student_B("Mohammed Saad Shaikh","BCA","3rd Year")
# s2.show_name()
# s2.show_course()
# s2.show_year()


class Person:
    def __init__(self,name):
        self.name = "Mohammed Saad Shaikh"

    def show_name(self):
        print(f"The Name Is : {self.name} ")

class Student_1:
    def __init__(self,course):
        self.course = course

    def show_course(self):
        print(f"The Course Is : {self.course}")

class Student_2(Person,Student_1):
    def __init__(self,name,course,year):
        Person.__init__(self,name)
        Student_1.__init__(self,course)
        self.year = year

    def show_year(self):
        print(f"The Year Is : {self.year}")

s3 = Student_2("Mohammed Saad Shaikh","BCA","3rd Year")
s3.show_name()
s3.show_course()
s3.show_year()