# class Employee:
#     salary = 234
#     increment = 20

#     @property
#     def salaryAfterIncrement(self):
#         return self.salary + self.salary * (self.increment / 100)

#     @salaryAfterIncrement.setter
#     def salaryAfterIncrement(self, new_salary):
#         self.increment = ((new_salary / self.salary) - 1) * 100

# e = Employee()
# print("Salary after 20% increment:", e.salaryAfterIncrement)  # 280.8

# e.salaryAfterIncrement = 280.8
# print("Calculated Increment %:", e.increment)               # 20.0

# class Employee:
#     salary = 300
#     increment = 35

#     @property
#     def salaryAfterIncrement(self):
#         return self.salary + (self.salary * (self.increment)/100)

#     @salaryAfterIncrement.setter
#     def salaryAfterIncrement(self,new_salary):
#         self.increment = ((new_salary/self.salary)-1) * 100

# e = Employee() 
# print(f"Salary After 35% Increment {e.salaryAfterIncrement}")
# # e.salaryAfterIncrement = 405


class Employee:
    salary = 300
    increment = 3

    def salary(self):
        return self.salary

    @property
    def salary_after_increment(self):
        return self.salary + (self.salary*self.increment/100)

    @salary_after_increment.setter
    def salary_after_increment(self,new_salary):
        self.increment = ((new_salary/self.salary)-1) * 100
e = Employee()
print(f"Salary of {self.salary} After 23% increment is {e.salary_after_increment}")