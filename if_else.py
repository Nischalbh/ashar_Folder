#  if else : conditional statement, if condition is true if block is execute
# elif
# else
#  syntax:
#  if condition:
# statement / action
# firstNumber = int(input("Enter the First number: "))
# secondNumber = int(input("Enter the second number: "))
# if firstNumber > secondNumber: 
#     print("first Number is greater than second Number.")
# elif secondNumber > firstNumber: 
#     print("Second Number is greater than First Number. ")
# else :
#     print("First  number and the second Number is equal.")


# simple Calculator
# firstNumber = float(input("Enter the First Number: "))
# operator = input("Enter the operator (+, -, *, /, //, %, **): ")
# secondNumber = float(input("Enter the Second Number: "))

# if operator == "+":
#     print("Answer is:", firstNumber + secondNumber)

# elif operator == "-":
#     print("Answer is:", firstNumber - secondNumber)

# elif operator == "*":
#     print("Answer is:", firstNumber * secondNumber)

# elif operator == "/":
#     if secondNumber != 0:
#         print("Answer is:", firstNumber / secondNumber)
#     else:
#         print("Cannot divide by zero.")

# elif operator == "//":
#     if secondNumber != 0:
#         print("Answer is:", firstNumber // secondNumber)
#     else:
#         print("Cannot divide by zero.")

# elif operator == "%":
#     if secondNumber != 0:
#         print("Answer is:", firstNumber % secondNumber)
#     else:
#         print("Cannot divide by zero.")

# elif operator == "**":
#     print("Answer is:", firstNumber ** secondNumber)

# else:
#     print("Invalid operator!")

# get password from user
# if the password is equal to admin, print login successful
# else, print login fail
admin = "Ankit@123"
password = input("Enter the Password: ")
if password == admin:
    print("login successful")
else:
    print("login Failed")

# nested if block 
# nested if else statement:
# if else block that exits inside another if else blocks
# get username from the User 
# get password from the user 
# if username is equal to "admin",
    #    if password is equal to "admin", print login sucess
    # else  print login failed
# else:
# print ("invalid username")
