# class Employee:
#     language = "Python"
#     salary = 2000000

#     def getInfo(self):
#         print(f"The Language Is {self.language} and the salary is {self.salary}")
# harry = Employee()
# # harry.language = "Java"
# harry.getInfo()

class Employee():
    name = "Saad"
    language = "PHP"
    salary = 3000000

    def getInfo(self):
        print(f"The Name Is : {self.name} , The Language Is : {self.language} And The Salary Is : {self.salary}")
    
    @staticmethod
    def greet():
        print(f"Good Morning")
saad = Employee()
saad.name = "Mohammed Saad Shaikh" 
saad.greet()
saad.getInfo()     