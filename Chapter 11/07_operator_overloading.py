# class Number:
#     def __init__(self,n):
#         self.n = n

#     def __add__(self,num):
#         return self.n + num.n

# n = Number(1)
# m = Number(2)

# print(n + m)

# class Number:
#     def __init__(self,n):
#         self.n = n

#     def __add__(self,num):
#         return self.n + num.n

# n = Number(123)
# m = Number(1230)
# print(n + m)

class Number:
    def __init__(self,n):
        self.n = n
    def __sub__(self,num):
        return self.n - num.n

n = Number(12312)
m = Number(9123)

print(n - m)