# from random import randint

# class Train:
#     def __init__(self,TrainNo):
#         self.TrainNo = TrainNo

#     def book(self,fro,to):
#         print(f"Ticket is booked in train no: {self.TrainNo} from {fro} to {to}")

#     def getStatus(self):
#         print(f"Train No: {self.TrainNo} is running on time")

#     def getFare(self,fro,to):
#         print(f"Ticket fare in train no: {self.TrainNo} from {fro} to {to} is {randint(1111,4444)}")

# t = Train(900123)
# t.book("Raigad","Chattisgad")
# t.getStatus()
# t.getFare("Raigad","Chattisgad")


# from random import randint

# class Train:
#     def __init__(self,TrainNo):
#         self.TrainNo = TrainNo

#     def book(self,fro,to):
#         print(f"Ticket Is Booked In Train No: {self.TrainNo} from {fro} to {to}")

#     def getStatus(self):
#         print(f"Train No : {self.TrainNo} is ruuning on time")

#     def fare(self,fro,to):
#         print(f"Ticket fare in Train No : {self.TrainNo} which is running from {fro} to {to} is {randint(1231,2331)}")

# t = Train(213123)
# t.book("Pune","Kolkata")
# t.getStatus()
# t.fare("Pune","Kolkata")


from random import randint

class Train:
    def __init__(self,TrainNo):
        self.TrainNo = TrainNo

    def book(self,fro,to):
        print(f"Your Ticket Is Booked In {self.TrainNo} which is running from {fro} to {to}")

    def getStatus(self):
        print(f"The TrainNo {self.TrainNo} is running on time")

    def fare(self,fro,to):
        print(f"The fare of train No {self.TrainNo} which is running from {fro} to {to} is {randint(12313,13121)}")


t = Train(123341)
t.book("Mumbai","Bihar")
t.getStatus()
t.fare("Mumbai","Bihar")