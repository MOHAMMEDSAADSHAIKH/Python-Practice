class Calculator:
    def __init__(self,n):
        self.n = n

    def square(self):
        print(f"The Square Of The Number Is : {self.n * self.n}")

    def cube(self):
        print(f"The Cube Of The Number Is: {self.n * self.n * self.n}")

    def square_root(self):
        print(f"The Square - Root Of The Number Is : {self.n ** 1/2}")

    @staticmethod
    def Hello():
        print("Hello there!")

a = Calculator(4)
a.Hello()
a.square()
a.cube()
a.square_root()