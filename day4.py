# # Indexing : get a single data/character from the sequences can be done only in ordered data (str,list,tuple)
# # b = "I am (learning "

# # print(b[5])

# my_List = ["ABC","hello","12", 50, 15.55, "hi", "500", 100, "good"]
# #  print out 15.55 from above list
# print(my_List[4])
# # access value from dict
# my_Dict = {1 : "ram" , 'a': "sita"}
# print(my_Dict["a"])
# print(my_Dict[1])

# # slicing: access multiple or a subset of data from the sequences
# # syntax: variable [start_index:end_index+1]

# a = "Mindrisers"
# print(a[0:4])
# print(a[4:10])
# b = "I am (learning "
# print(b[0:4])
# print(b[6:14])
# print(b[6:11])

# my_List = ["ABC","hello","12", 50, 15.55, "hi", "500", 100, "good"]
# print(my_List[2:7])
# print(my_List[:7])
# print(my_List[3:])

my_hobbies = ["sleeping", "playing valorent", "listening music"]

print("I like", my_hobbies[0])
print("I like", my_hobbies[1])
print("I like", my_hobbies[2])

#  create a dictionary with name (values should be string), age(integer), address(string), hobbies(list) as key
# print out the introduction using the data provided in the above dictionary
# access hobbies
# print out hiking
# print out painting
# print out gaming
# print out reading
# print out paint
# print out travel
# print out read
intro = {
    "name": "Ram",
    "age": 25,
    "address": "KTM",
    "hobbies": ["hiking", "traveling", "painting", "gaming", "reading"]
}
print(f"My name is {intro['name']}.")
print(f"I am {intro['age']} years old.")
print(f"I live in {intro['address']}.")
print(f"I like {intro['hobbies'][0]}.")
print(f"I like {intro['hobbies'][2]}.")
print(f"I like {intro['hobbies'][3]}.")
print(f"I like {intro['hobbies'][4]}.")
print(f"{intro['hobbies'][2][:5]}")
print(f"{intro['hobbies'][1][:6]}")
print(f"{intro['hobbies'][4][:4]}")

# change cat into a fruit
# the output should be a tuple
fruits = ("apple", "banana", "mango", "orange", "cat", "watermelon", "papaya")
fruit_list = list(fruits)
fruit_list[4] = "grapes"
fruits = tuple(fruit_list)
print(fruits)
a = [1, 2, 3]
b = [1, 2, 3]
print(a in b)
