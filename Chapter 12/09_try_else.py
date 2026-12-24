try:
    marks1 = int(input("Enter Your 1st Subject's Marks: "))
    marks2 = int(input("Enter Your 2nd Subject's Marks : "))
    if marks1>marks2:
        print("The Marks You Got In Subejct 1 Is Greater Than That Of Subject 2")
    else:
        print("The Marks You Got In Subejct 2 Is Greater Than That Of Subject 1")
except ValueError:
    print("Please Enter Numeric Values Only")
else:
    print(f"The Marks Entered For The 1st Subject Is : {marks1}")
    print(f"The Marks Entered For The 2nd Subejct Is : {marks2}")