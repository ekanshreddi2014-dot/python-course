#inheritence:function by which a class passes down its features to another class.the class the receives the feature is called child class and the classs giving them the feaures is called the parent class.
#example:
# class car:
#     def __init__(self,seats,speed,mileage):
#         self.seats = seats
#         self.speed = speed
#         self.mileage = mileage
#     def sound(self):
#         print("wroom")
# class sedan(car):
#     def car_type(self):
#         print("sedan car")
# sedan_obj1 = sedan(4,150,"9 km/h")
# print(sedan_obj1.seats)
# print(sedan_obj1.speed)
# print(sedan_obj1.mileage)
# sedan_obj1.sound()
# sedan_obj1.car_type()
#super keyword:super keyword gives you the access to the access to the parent class without naming it witout passing self.
#example:
# class person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
# class student(person):
#     def __init__(self,name,age,roll_no):
#         super().__init__(name,age)
#         self.roll_no = roll_no
# student1 = student("jake",6,1)
# print(student1.name)
# print(student1.age)
# print(student1.roll_no)
#overriding a method:if the child class defines a method with the same name as the parent class,the childs method is used instead of the parents.
#issubclass:checks whether one class inherits from another and iit returns true or false.
#example:
# class vehicle:
#     def __init__(self,brand,speed,colour):
#         self.brand = brand
#         self.speed = speed
#         self.colour = colour
#     def info(self):
#         print(self.brand," runs at ",self.speed," and is ",self.colour," in colour.")
# class car(vehicle):
#     def __init__(self,brand,speed,colour,door):
#         super().__init__(brand,speed,colour)
#         self.door = door
#     def info(self):
#         super().info()
#         print("it has ",self.door," doors.")
# vehicle_car = car("mercedes",250,"black",4)
# vehicle_car.info()
# print(issubclass(car,vehicle))
#activities:
# My Family Trait Tree
# Outline:
# A My Family Trait Tree program that builds
#  a parent class holding shared family traits, a child class that inherits and adds its own details
# , overrides a method to show everything together, and checks the family connection with issubclass().
#steps:
# Step 1: Create a parent class called FamilyMember that stores shared traits like eye colour and height.

# Step 2: Create a child class called Kid that inherits from FamilyMember.

# Step 3: Give Kid its own details, then use super() ._ init_() to pull in the parent's traits too.

# Step 4: Override show_traits() inside Kid to display the kid's own details plus the inherited ones.

# Step 5: Add a brand new method inside Kid that only the child class has.

# Step 6: Create a Kid object and call both the overridden method and the new method.

# Step 7: Check with issubclass() whether Kid truly is a subclass of FamilyMember.

#solution:

class family_member:
    def __init__(self,eye_colour,height):
        self.eye_colour = eye_colour
        self.height = height
    def show_traits(self):
        print("The eye colour is ",self.eye_colour,"and the average height is ",self.height)
class kid(family_member):
    def __init__(self,eye_colour,height,weight,age,play_time):
        self.weight = weight
        self.age = age
        self.play_time = play_time
        super().__init__(eye_colour,height)
    def show_traits(self):
         print("The eye colour is ",self.eye_colour,"and the height is ",self.height," his weight is ",self.weight," and his age is ",self.age," .")
    def play(self):
        print("Average play time is ",self.play_time," .")
kid1 = kid("blue","5 feet",48,14,"2 hours a day")
kid1.show_traits()
family_member.show_traits(kid1)
print(issubclass(kid,family_member))