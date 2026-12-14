class Employee:
    name = "Mohammed Saad Shaikh"
    language = "Python" #this is a class attribute
    salary = 2000000 #this is a class attribute

Saad = Employee()
Saad.name = "Saad"#this is know as instance attribute
print(Saad.name,Saad.language,Saad.salary)

rohan = Employee()
rohan.name = "Rohan Raja Ram Roy" #this is known as an instance attribute
print(rohan.name,rohan.language,rohan.salary)