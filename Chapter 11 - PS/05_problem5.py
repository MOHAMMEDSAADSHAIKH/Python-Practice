# # cl def __init__(self, components):
# #         self.components = components   # e.g., [1, 2, 3]

# #     def __add__(self, other):
# #         result = []
# #         for i in range(len(self.components)):
# #             result.append(self.components[i] + other.components[i])
# #         return Vector(result)

# #     def __mul__(self, other):
# #         dot_product = 0
# #         for i in range(len(self.components)):
# #             dot_product += self.components[i] * other.components[i]
# #         return dot_product

# #     def __str__(self):
# #         return str(self.components)

# # v1 = Vector([1, 2, 3])
# # v2 = Vector([4, 5, 6])

# # print("Sum:", v1 + v2)           # Output: [5, 7, 9]
# # print("Dot Product:", v1 * v2)   # Output: 32ass Vector:
   

# # class Vector:
# #     def __init__(self,x,y,z):
# #         self.x = x
# #         self.y = y
# #         self.z = z

# #     def __add__(self,other):
# #         result = Vector(self.x + other.x,self.y + other.y, self.z + other.z)
# #         return result

# #     def __mul__(self,other):
# #         result = self.x * other.x + self.y * other.y + self.z * other.z 
# #         return result

# #     def __str__(self):
# #         return f"Vector({self.x},{self.y},{self.z})"

# # v1 = Vector(1,2,3)
# # v2 = Vector(4,5,6)
# # v3 = Vector(7,8,9)

# # print(v1 + v2)
# # print(v1 * v2)

# # print(v1 + v3)
# # print(v1 * v3)

# # print(v2 + v3)
# # print(v2 * v3)

# # class Vector:
# #     def __init__(self,x,y,z):
# #         self.x = x
# #         self.y = y
# #         self.z = z

# #     def __add__(self,other):
# #         result = Vector(self.x + other.x,self.y + other.y,self.z + other.z)
# #         return result 
    
# #     def __mul__(self,other):
# #         result = self.x * other.x + self.y * other.y + self.z * other.z
# #         return result

# #     def __str__(self):
# #         return f"Vector({self.x},{self.y},{self.z})"

# # v1 = Vector(1,2,3)
# # v2 = Vector(4,5,6)
# # v3 = Vector(7,8,9)

# # print(v1 + v2)
# # print(v1 * v2)

# # print(v1 + v3)
# # print(v1 * v3)

# # print(v2 + v3)
# # print(v2 * v3)

# class Vector:
#     def __init__(self,x,y,z):
#         self.x = x
#         self.y = y
#         self.z = z

#     def __add__(self,other):
#         result = Vector({self.x + other.x, self.y + other.y, self.z + other.z})
#         return result

#     def __mul__(self,other):
#         result = (self.x * other.x + self.y * other.y + self.z * other.z)
#         return result

#     def __str__(self):
#         return f"Vector ({self.x,self.y,self.z})"

# v1 = (1,2,3)
# v2 = (4,5,6)
# v3 = (7,8,9)

# print(v1 + v2)
# print(v1 * v2)


# print(v1 + v3)
# print(v1 * v3)


# print(v2 + v3)
# print(v2 * v3)


class Vector:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self,other):
        result = Vector(self.x + other.x,self.y + other.y,self.z + other.z)
        return result

    def __mul__(self,other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result

    def __str__(self):
        return f"Vector ({self.x,self.y,self.z})"

v1 = Vector(1,2,3)
v2 = Vector(4,5,6)
v3 = Vector(7,8,9)

print(v1 + v2)
print(v1 * v2)


print(v1 + v3)
print(v1 * v3)

print(v2 + v3)
print(v2 * v3)