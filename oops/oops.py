# oop: object orinted programming 

#  class : structure, blueprint
# object : data created using class(real world entity)

# class class_name: 
    # attributes : variables
    # method : functions, self: is a compulsory
    # parameter: takes object as a argument 
class student:
    name = 'Ram'
    roll = '1'
    age = '30'
    clas = '10 th'

obj1 = student()
print(obj1.name)
print(obj1.roll)
print(obj1.age)
print(obj1.clas)

obj2 = student()
obj2.name = 'sita'
obj2.roll = '2'
obj2.age = '20'
obj2.clas = '9'
obj2.att2 = 'abc'
print(obj2.name)
print(obj2.age)
print(obj2.roll)
print(obj2.clas)
print(obj2.att2)


