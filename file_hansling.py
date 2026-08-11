# flie handling : manipulation of file programatically

# open the file 
# f = open('path_of_file', 'mode') mode be r w e
#  close
# f.close()
# f = open('file1.txt', 'r')
# a = f.read()
# print(a)
#  write in file (mode:w) and file also created if no file is created found in the path
# f = open('file1.txt', 'w')
# f.write("i am Nischal Bhattarai")
# f.close()
# append (mode:a): new data is added at the end of old data, file is created if no file found in the path 
# f = open('file1.txt', 'a')
# f.write("Edit")
# f.close()



# def login():
#     username = input("Enter Username: ")

#     file = open("users.txt", "r")

#     found = False

#     while True:
#         user = ""

#         while True:
#             ch = file.read(1)

#             if ch == "":
#                 break

#             if ch == ",":
#                 break

#             user = user + ch

#         if user == "":
#             break

#         if username == user:
#             found = True
#             break

#     file.close()

#     if found:
#         print("Login Successful!")
#     else:
#         print("Invalid Username!")


# def menu():
#     print("1. Register")
#     print("2. Login")
#     print("3. Exit")


# while True:
#     menu()
#     choice = input("Enter Choice: ")

#     if choice == "1":
#         username = input("Enter Username: ")

#         file = open("users.txt", "a")
#         file.write(username + ",")
#         file.close()

#         print("Registration Successful!")

#     elif choice == "2":
#         login()

#     elif choice == "3":
#         print("Thank You")
#         break

#     else:
#         print("Invalid Choice")

