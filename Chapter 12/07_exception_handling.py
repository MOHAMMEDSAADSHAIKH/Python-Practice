# try:
#     a = int(input("Enter A Number: "))
#     print(f"The Value You Have Entered Is {a}")
# except ValueError as e:
#     print("Please Enter Numeric Values Only!")
# finally:
#     print("Routine Checkup Completed!")


try:
    a = int(input("Enter Numerator: "))
    b = int(input("Enter Denominator: "))
    result = a/b
except ValueError:
    print("Please Enter Numeric Values Only!")
except ZeroDivisionError:
    print("Denominator Can Not Be Zero!")
else:
    print(f"The Result After Dividing {a} by {b} is : {result}")
finally:
    print("Routine Checkup Completed!")