# class Animals:
#    pass
# class Pets(Animals):
#    pass
# class Dog(Pets):
#     @staticmethod
#     def bark():
#         print("Bow! Bow!")

# a = Animals()
# p = Pets()
# d = Dog()
# d.bark()


class Animals:
    pass
class Pets(Animals):
    pass
class Dog (Pets):
    @staticmethod
    def bark():
        print("BOW BOW !!!")
d = Dog()
d.bark()