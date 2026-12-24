# class InvalidMarksError (Exception):
#     pass
# try:
#     marks = int(input("Enter Your Marks From (0 - 100): "))
#     if marks>100 or marks<0:
#         raise InvalidMarksError("Please Enter The Marks Between 0 And 100 Only!")
# except ValueError:
#     print("Please Enter Numeric Values Only!")
# except InvalidMarksError as e:
#     print("Custom Error : ",e)
# else:
#     print(f"The Marks Entered Is : {marks}")
# finally:
#     print("Routine Checkup Completed!")

class InvalidMarksError (Exception):
    pass
try:
    marks = int(input("Enter Marks Between 0 and 100 Only: "))
    if marks>100 or marks<0:
        raise InvalidMarksError("Please Enter The Marks Between 0 And 100 Only!")
except ValueError:
    print("Please Enter Numeric Values Only")
except InvalidMarksError as e:
    print("Custom Error : ",marks)
else:
    print(f"The Marks Entered Is: {marks}")
finally:
    print("Routine Checkup Completed!")