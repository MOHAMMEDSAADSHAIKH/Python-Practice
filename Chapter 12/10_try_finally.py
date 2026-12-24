def mymarks():
    class InvalidMarksError (Exception):
        pass
    try:
            marks = int(input("Enter Your Marks: "))
            if marks>100 or marks<0:
                 raise InvalidMarksError("Please Enter The Marks Between 0 and 100 Only")
            elif marks>80 and marks<=100:
                print("You Have Got An ( A - Grade )")
            elif(marks>60 and marks<=80):
                print("You Have Got A ( B - Grade)")
            elif(marks>40 and marks<=60):
                print("You Have Got A ( C - Grade )")
            elif(marks>33 and marks<=40):
                print("You Have Got A ( D - Grade )")
            else:
                print("You Got A ( F - Grade ) . You Have Failed")
    except ValueError:
            print("Please Enter Numeric Values Only")
    except InvalidMarksError as e:
         print("Custom Error: ",e)
    finally:
            print("Grade Allocation Completed Based On The Marks Entered")
mymarks()