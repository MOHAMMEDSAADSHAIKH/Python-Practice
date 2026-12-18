# class Programmer:
#     company = "Microsoft"

#     def __init__(self,name,salary,pin):
#         self.name = name
#         self.salary = salary
#         self.pin = pin

# p = Programmer("Saad",1500000,123123)
# print(p.name,p.salary,p.pin)

# r = Programmer("Rahul",2000000,213111)
# print(r.name,r.salary,r.pin)


class Programmer:
    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = Programmer("Saad",3000000,1239321)
print(p.name,p.salary,p.pin)

r = Programmer("Ram",3000000,1234441)
print(r.name,r.salary,r.pin)        