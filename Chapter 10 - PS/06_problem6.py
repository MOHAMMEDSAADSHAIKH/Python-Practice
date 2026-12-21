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