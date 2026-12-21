# class TwoDVector:
#     def __init__(self,i,j):
#         self.i = i 
#         self.j = j 

#     def show(self):
#         print(f"The Value of vectors are {self.i}i + {self.j}j")

# class ThreeDVector(TwoDVector):
#     def __init__(self,i,j,k):
#         super().__init__(i,j)
#         self.k = k

#     def show(self):
#         print(f"The Value Of Vectors Are {self.i}i + {self.j}j + {self.k}k")

# a = TwoDVector(1,2)
# a.show()
# b = ThreeDVector(5,6,9)
# b.show()


class TwoDVector:
    def __init__(self,i,j):
        self.i = i
        self.j = j
    def show(self):
        print(f"The Value Of The Vectors Are {self.i}i + {self.j}j")

class ThreeDVector(TwoDVector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k = k
    def show(self):
        print(f"The Value Of The Vectors Are {self.i}i + {self.j}j + {self.k}k")

a = TwoDVector(1,2)
a.show()
b = ThreeDVector(4,1,9)
b.show()