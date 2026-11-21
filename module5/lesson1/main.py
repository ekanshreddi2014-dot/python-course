#objects oriented programming:object oriented programing is a way of writing programs by thinking of everything as a real world objects that have features and can do action.
#class:a class is blueprint that defines what data or behavour willl somemthing have.
#object:an object is a real thing made from a class which holds actual data based on class blueprint.
#attribute:they are the features or details of an object , they are the variables that live inside an object.
#__init__:it is a special method that runs automatically whe you create an object,it is called constructor.
#example:
# class dog:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def bark(self):
#         print(self.name,"says woof")
# dog1 = dog("sandy",10)
# dog2 = dog("sandy 2.0",9)
# dog1.bark()
# dog2.bark()
# print(dog1.name)
# print(dog1.age)
# print(dog2.name)
# print(dog2.age)
#classroom activity:
# Student Class
# Outline:
# Write a program to create a class with the name Student and perform the following tasks - 1. Declare a variable grade 2. Print a sentence inside the class 3. Create an object of class student and see the output
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/Object-Oriented_Programming_bpc-7d2e.zip
# Class Vehicle
# Outline:
# Write a program to create a class Vehicle and perform the following tasks - 1. Create an __init__ method with arguments - max_speed and mileage 2. Create an object of class Vehicle and pass the maximum speed and mileage of the car 3. Print the values of max_speed and mileage by using the object
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/Object-Oriented_Programming_bpc-7d2e.zip
# Class Parrot
# Outline:
# Write a program to create a class Parrot and perform the following tasks - 1. Create a class variable species 2. Create a __init__ method that has instance variables - name and age 3. Create instances of class Parrot, passing arguments as well 4. Print Class variable by accessing it 5. Print Instance variables as well
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/Object-Oriented_Programming_bpc-7d2e.zip
#solution1:
class student:
    grade = 7
    print("hi i am a student of grade",grade)
student1 = student()
#solution2:
class vehicle:
    def __init__(self,mileage,max_speed):
        self.mileage = mileage
        self.max_speed = max_speed 
vehicle1 = vehicle("10km/L",100)
print(vehicle1.max_speed,vehicle1.mileage)
#solution3:
class parrot:
    species = "bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age
parrot1 = parrot("melody",5)
parrot2 = parrot("sandy",6)
print(parrot1.name,parrot1.age)
print(parrot2.name,parrot2.age)
print("the species of the folllowing object is: ",parrot1.species)