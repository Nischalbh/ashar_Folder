# pillers of oop: 
# inheritance , polymorphism, encapsulation, abstraction 
# inheritance:
# uses of concept of base and derived class, parent and child class super and sub class 
# new attri and method can be defined in the child class 
# existing properties of parent class can be modified by overriding method(method name in child class should be sme as the method name in the parent class  

# class car :
#     seats = None
#     doors = None
#     color = None
#     brand = None

#     def get_details(self):
#         self.seats = seats
#         self.doors = doors
#         self.color = color
#         self.brand = brand
#     def show(self):
#         print(f"'''Brand:{self.brand}
#               color: {self.color}'''")

# poloymorphism : ply multi, morph: form depends on the object 
#  multiple class with the method is being called 

class Animal:

    def details(self, eyes, ears, legs):
        self.eyes = eyes
        self.ears = ears
        self.legs = legs

    def show_details(self):
        print(self.eyes, self.ears, self.legs)


class Dog(Animal):

    def dog_details(self, color):
        self.color = color

    def sound(self):
        print("Woof Woof")

    def move(self):
        print("Dog is running")

    def show_details(self):       # override
        print(self.eyes, self.ears, self.legs, self.color)


class Bird(Animal):

    def bird_details(self, wings):
        self.wings = wings

    def sound(self):
        print("Chirp Chirp")

    def move(self):
        print("Bird is flying")

    def show_details(self):       # override
        print(self.eyes, self.ears, self.legs, self.wings)


# Dog
dog = Dog()
dog.details(2, 2, 4)
dog.dog_details("Black")

dog.show_details()
dog.sound()
dog.move()


# Bird
bird = Bird()
bird.details(2, 2, 2)
bird.bird_details(2)

bird.show_details()
bird.sound()
bird.move()