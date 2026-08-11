# User बाट length र breadth लिनुहोस् अनि rectangle को area र perimeter दुवै calculate गरेर print गर्नुहोस्।
# length = (int(input("Enter the length of the rectangle: ")))
# breadth = (int(input("Enter the breadth of the rectangle: ")))
# print("Area is", length * breadth)
# print("perimeter is",  2 * (length + breadth))

#  medium question
# fruits = ["apple", "mango", "banana", "orange", "papaya"]
# print(fruits[0])
# print(fruits[4])
# print(fruits[1:4])
# fruitsTuple = tuple(fruits)
# print(fruitsTuple)
#  hard
# principal = float(input("Enter the principle amount: "))
# Rate = float(input("Enter the rate of the amount: "))
# Time = float(input("Enter the time in year: "))
# S_I = (principal * Rate * Time)/100
# print("the interest is: ", S_I)
# # dict
# Data = {
#     "principal": principal,
#     "Rate": Rate,
#     "Time": Time,
#     "Simple_Interest": S_I
# }
# print(f"with a principal of {Data['principal']} at a {Data['Rate']}% rate over{Data['Time']},the interest comes to {Data['Simple_Interest']}")
#  same question to clear the concept of dict
# length = int(input("Enter the length of the rectangle: "))
# breadth = int(input("Enter the breadth of the rectangle: "))
# Area = length * breadth
# peri = 2 * (length + breadth)
# print("the area of the rectangle is: ", Area)
# print("the perimeter of the rectangle is :  ", peri)
# # dict

# rectangleData = {
#     "length" : length,
#     "breadth" : breadth,
#     "Area" : Area,
#     "perimeter" : peri 
# }
# print(f"length {rectangleData['length']} and breadth {rectangleData['breadth']} of the rectangle area is {rectangleData['Area']}and the perimeter is {rectangleData['perimeter']}")

Item_1 = input("Enter the Item 1: ")
Item_1_Quantity = int(input("Enter the Quantity of the [Item_1]"))
Item_1_Price = float(input("Enter the price of the item"))
Item_2 = input("Enter the Item 2: ")
Item_2_Quantity = int(input("Enter the Quantity of the [Item_2]"))
Item_2_Price = float(input("Enter the price of the item"))
Item_3 = input("Enter the Item 3: ")
Item_3_Quantity = int(input("Enter the Quantity of the [Item_3]"))
Item_3_Price = float(input("Enter the price of the item"))
# calculate
item1Calculate = Item_1_Quantity * Item_1_Price
item2Calculate = Item_2_Quantity * Item_2_Price
item3Calculate = Item_3_Quantity * Item_3_Price
grandTotal = item1Calculate + item2Calculate + item3Calculate
# dict
Shopping_Bill = {
    "Item 1" : item1Calculate,
    "Item 2" : item2Calculate,
    "Item 3" : item3Calculate,
    "Total" : grandTotal
}
Item_dict = {
    "Item 1" : Item_1,
    "Item 2" : Item_2,
    "Item 3" : Item_3
}
Item_quantity = {
    "Item 1" : Item_1_Quantity,
    "Item 2" : Item_2_Quantity,
    "Item 3" : Item_3_Quantity
}
print(f"""Item 1:{Item_dict['Item 1']} X {Item_quantity['Item 1']} = {Shopping_Bill['Item 1']}
      Item 2: {Item_dict['Item 2']} X {Item_quantity['Item 2']} = {Shopping_Bill['Item 2']}
      Item 3: {Item_dict['Item 3']} X {Item_quantity['Item 3']} = {Shopping_Bill['Item 3']}
      grand total is {Shopping_Bill['Total']}""")