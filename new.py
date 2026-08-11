# get user detail from user like, name, age, addresss, contant details
# define a function : intro with name, age, addresss, contant, ...... parameter that print out the introduction fo the user
# using parameter and arguments print out the introduction of 3 users

# def intro(name, age, address, contact):
#     print("user Introduction")
#     print("Name: ",name)
#     print("Age:", age)
#     print("address: ",address)
#     print("Contact:", contact)

# name1 = input("Enter the name of the user: ")
# age1 = input("Enter the age of the userL")
# address1 = input("Enter the address of the user: ")
# contact1 = input("Enter contact off the user: ")

# name2 = input("Enter the name of the user: ")
# age2 = input("Enter the age of the userL")
# address2 = input("Enter the address of the user: ")
# contact2 = input("Enter contact off the user: ")

# name3 = input("Enter the name of the user: ")
# age3 = input("Enter the age of the userL")
# address3 = input("Enter the address of the user: ")
# contact3 = input("Enter contact off the user: ")

# intro(name1, age1, address1, contact1)
# intro(name2, age2, address2, contact2)
# intro(name3, age3, address3, contact3)

# calculator
# def sum(a, b):
#     return a + b
# def sub(a, b):
#     return a - b
# def multiply(a, b):
#     return a * b
# def divide(a, b):
#     if b == 0:
#         return "Cannot divide by zero!"
#     return a / b
# num1 = float(input("Enter the first number: "))
# operator = input("Enter the operator (+, -, *, /): ")
# num2 = float(input("Enter the second number: "))
# if operator == "+":
#     print("Result =", sum(num1, num2))
# elif operator == "-":
#     print("Result =", sub(num1, num2))
# elif operator == "*":
#     print("Result =", multiply(num1, num2))
# elif operator == "/":
#     print("Result =", divide(num1, num2))
# else:
#     print("Invalid operator!")

# Account Task: implement function
# define a dictionary with username as key and password as value. {"ram":"rampass"}
# define a dictionary with username as key and initial balance as value. {"ram":5000}
# get username and password from user
# check if the enter data are correct     # create a function for login
# if entered data are not correct: print a statement
# if enterd data are correct: show the user 2 choices
# implement while loop
# 1: show details, 2: add balance, 3.exit             # function for show detail, add_balance
# if choice is 1: show the initial balance of the user
# if choice is 2: ask user the amount to add then add the amount to the initial balance and print it out
# if 3: exit: end the program

# User Dictionary
users = {
    "ram": {
        "password": "ram123",
        "usertype": "buyer"
    },
    "hari": {
        "password": "hari123",
        "usertype": "seller"
    }
}

# Product Dictionary
products = {
    "Laptop": {
        "price": 80000,
        "seller": "hari"
    },
    "Mobile": {
        "price": 30000,
        "seller": "hari"
    }
}

def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    if username in users:
        print("Login Successful")
        return username
    else:
        print("Invalid Login")
        return None

def buyer_menu(username):
    print("1. View Products")
    print("2. Buy Product")

    choice = input("Enter Choice: ")

    if choice == "1":
        for product in products:
            print(product, products[product]["price"])

    elif choice == "2":
        pname = input("Enter Product Name: ")

        if pname in products:
            qty = int(input("Enter Quantity: "))

            price = products[pname]["price"]
            total = price * qty

            print("Total =", total)

        else:
            print("Product Not Found")

    else:
        print("Invalid Choice")

def seller_menu(username):
    print("1. View My Products")
    print("2. Add Product")

    choice = input("Enter Choice: ")

    if choice == "1":

        print(products)

        for product in products:
            if products[product]["seller"] != username:
                print(product, products[product]["price"])
    elif choice == "2":
        pname = input("Enter Product Name: ")
        price = float(input("Enter Price: "))
        products[pname] = {
            
            "price": price,
            
            "seller": username
        }
        print("Product Added")
    else:
        print("Invalid Choice")
logged_user = login()
if logged_user:
    
    if users[logged_user]["usertype"] == "buyer":
        
        buyer_menu(logged_user)
    else:
        seller_menu(logged_user)