#  create a dictionary with username as key and password as value {"ram":"ram password"}
# # get username from the user
# # check if username exist in the dictionary
# # if no: print user doesn't exist
# # if yes: get password from user, check if the password and the value in the dictionary is correct
# #        if yes: print login success
# #        if no: print incorrect password

# dict = {
#     "Nischal": "Nischal@123",
#     "Ankit": "Ankit@123",
#     "Hari": "Hari@123"
# }
# userName = input("Enter the Username: ")
# if userName in dict:
#     password = input("Enter the Password: ")

#     if password == dict[userName]:
#         print("Login Success")
#     else:
#         print("Incorrect Password")
# else:
#     print("User doesn't exist")

#  implement while loop
# # get marks from user (0 - 100)
# #  if the marks is greater than equal to 90 less than 100 print a statement ( eg. excellent)
# # grater than equal to 80 and less than 90 print a statement 
# # grater than equal to 70 and less than 80 print a statement 
# # <= 60 and > than 70 print a statemnet
# # <= 50 and > 60 print a statemanet 
# if the number is in minus and the above 100 then the error show enter the number in the % form 

# while True:
#     mark = int(input("Enter the marks (0-100): "))

#     if mark < 0 or mark >100 :
#         print("Error! Please enter the marks up to 0 to 100.")
#     elif 90 <= mark <=100 :
#         print("Excellent")
#     elif 80 <= mark <90:
#         print("Very Good")
#     elif 70 <= mark <80 :
#         print("Good")
#     elif 60 <= mark <70 :
#         print("Average")
#     elif 50 <= mark <60 :
#         print("Pass")
#     else:
#         print("Fail")
#     choice = input("Do you want to enter another mark? (yes/no): ")
#     if choice == "no":
#         print("Program Ended.")
#         break
    
# Review = float(input("Enter the review: "))
# if Review > 4.5:
#     print("Extraordinary")
# elif Review > 4:
#     print("Excellent")
# elif Review > 3:
#     print("Good")
# elif Review > 2 :
#     print("Fair")
# else:
#     print("Poor")

# Accounting
# define a dictionary with username as key and password as value
# {"ram":"rampass"}
# define a dictionary with username as key and initial balance as value
# {"ram":5000}
# get username and password from user
# check if the enter data are correct
# if entered data are not correct: print a statement
# if enterd data are correct: show the user 2 choices
# 1: show details, 2: add balance
# if choice is 1: show the initial balance of the user
# if choice is 2: ask user the amount to add then add the amount to the initial balance and print it out


users = {    # Dict with username as key and password as value
    "ram": "ram@123",
    "sita": "sita@123",
    "hari": "hari@123"
}


balances = { # dict with username and value 
    "ram": 1000,
    "sita": 500.5,
    "hari": 100
}

while True:
    userName = input("Enter the Username: ")

    if userName in users:
        password = input("Enter the Password: ")

        if password == users[userName]:
            print("Login Successful!")
            while True:
                print("\n1. Show Details")
                print("2. Add Balance")
                print("3. Exit")

                choice = int(input("Enter your choice: "))

                if choice == 1:
                    print("Username:", userName)
                    print("Balance:", balances[userName])

                elif choice == 2:
                    amount = float(input("Enter amount to add: "))
                    balances[userName] += amount
                    print("Balance Added Successfully!")
                    print("New Balance:", balances[userName])

                elif choice == 3:
                    print("Thank you!")
                    break  

                else:
                    print("Invalid Choice!")

            break 

        else:
            print("Incorrect Password! Try Again.")

    else:
        print("User doesn't exist! Try Again.")