#  class Person:
#     def __init__(self,name):
#         self.name = name
#     def show_name(self):
#         print(f"Name : {self.name}")
# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course
#     def show_course(self):
#         print(f"Course: {self.course}")
# s1 = Student("Mohammed Saad Shaikh","MCA")
# s1.show_name()
# # s1.show_course()

# class Person:
#     def __init__(self,name):
#         self.name = name

#     def show_name(self):
#         print(f"The Name Is : {self.name}")


# class Student(Person):
#     def __init__(self,name,course):
#         super().__init__(name)
#         self.course = course

#     def show_course(self):
#         print(f"The Course Is : {self.course}")


# s = Student("Mohammed Saad Shaikh","BCA 3rd Year")
# s.show_name()
# s.show_course()


class Person:
    def __init__(self,name):
        self.name = name
    
    def show_name(self):
        print(f"The Name Is : {self.name}")

class Student(Person):
    def __init__(self,name,course):
        super().__init__(name)
        self.course = course

    def show_course(self):
        print(f"The Course Is : {self.course}")

s = Student("Mohammed Saad Shaikh","BCA")
s.show_name()
s.show_course()