# class Employee:
#     language = "C"
#     salary = 1000000

#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print(f"My Name Is {self.name}, I'm a {saad.language} developer and My salary is {self.salary}")

# saad = Employee("Saad",2000000,"Java")
# # saad.name = "Mohammed Saad Shaikh"
# saad.display()

# class Employee:
#     language = "C"
#     salary = 1000000

#     def __init__(self, name, salary, language):
#         self.name = name
#         self.salary = salary
#         self.language = language

#     def display(self):
#         print(f"My Name Is {self.name}, I'm a {self.language} developer and My salary is {self.salary}")

# saad = Employee("Saad", 2000000, "Java-Script")
# # saad.name = "Mohammed Saad Shaikh"
# saad.display()


class Employee:
    language = "Java-Script"
    salary = 2000000

    def __init__(self,name,salary,language):
        self.name = name
        self.salary = salary
        self.language = language

    def getInfo(self):
        print(f"The Name Is : {self.name}, The Language Is : {self.language} And The Salary Is : {self.salary}")

saad = Employee("Mohammed Saad Shaikh","Python",3000000)
saad.getInfo()