# # loop in python
# # for loop
# # for eg
# # for i in range(5):
# #     print(i)
# # for i in range(1, 4):
# #     for j in range(1, 4):
# #         print(i, "x", j, "=", i*j)

# # while loop missing

# # for loop : 
# # iterable: sequencial data type
# # iteration : process moving from frist index of sequences to last index sequence
# # iterator : variable used to perfrom iteration in itrtable
# # for iterator in iterable 
# # block of code 
# # a = [1, 2, 3, 4, 5]

# # for i in a :
# #     # print("this a for loop", i)
# # break : wnd the loop
# # continue : skip current loop and start the new loop

# # while a > b :
# #     if a ==2:
# #         break
# #     a+= 1
    
# #     a = 0
# #     b = 5
# #     while a > b :
# #     if a ==2:
# #         continue
# #     print("A is greater than b", a)
    
    
#     # implement while loop in a simple calculator 
#     # start while loop
#     # while block contains the calculator logic
#     # after calculation, ask user if they want to continue (yes/no)
#     # use break or continue
    
# # num1 = float(input("enter the first number:  "))
# # operator = input("enter the operator (+ , - , * , /): ")
# # num2 = float(input("enter the second number: "))

# # if operator == "+":
# #         print("Result =", num1 + num2)
# #     elif operator == "-":
# #         print("Result =", num1 - num2)
# #     elif operator == "*":
# #         print("Result =", num1 * num2)
# #     elif operator == "/":
# #         if num2 != 0:
# #             print("Result =", num1 / num2)
# #         else:
# #             print("Cannot divide by zero.")
# #     else:
# #         print("Invalid operator.")
# #         continue

# # choice = input("Do you want to continue? (yes/no): ").lower()

# # print("Calculator closed.")




# while True:
#     num1 = float(input("Enter the first number: "))
#     operator = input("Enter the operator (+, -, *, /): ")
#     num2 = float(input("Enter the second number: "))

#     if operator == "+":
#         print("Result =", num1 + num2)
#     elif operator == "-":
#         print("Result =", num1 - num2)
#     elif operator == "*":
#         print("Result =", num1 * num2)
#     elif operator == "/":
#         if num2 != 0:
#             print("Result =", num1 / num2)
#         else:
#             print("Cannot divide by zero.")
#     else:
#         print("Invalid operator.")
#         continue

#     choice = input("Do you want to continue? (yes/no): ")

#     if choice == "no":
#         print("Calculator closed.")
#         break

# # create a list 
# # using for loop print out the sentence using each word in the list 

# # implement while loop
# # get marks from user (0 - 100)
# #  if the marks is greater than equal to 90 less than 100 print a statement ( eg. excellent)
# # grater than equal to 80 and less than 90 print a statement 
# # grater than equal to 70 and less than 80 print a statement 
# # <= 60 and > than 70 print a statemnet
# # <= 50 and > 60 print a statemanet 