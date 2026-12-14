class Employee:
    language = "Python"
    salary = 2000000

harry = Employee()
harry.language = "JavaScript"
harry.name = "Harry" #this is an instance attribute
print(harry.name,harry.language,harry.salary)