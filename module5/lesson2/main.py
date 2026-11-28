#method:method is a function that is defined inside the class that describes somethig that an object can do with its own data.
#example:
# class beaver:
#     def teeth(self):
#         print("the teeth grow constantly and they have to constantly chew wood so there teeth don t grow too long")
# beaver1 = beaver()
# (beaver1.teeth())
#constructor and destructor:__init__ is a constructor.a constructor runs automatically when an object is created.
#                           __del__ is a destructor.a destructor runs autoatically when an object is destroyed.
#enumerate:its a built in function that adds a counter to anything you loop over.
#example:
# snacks = ("chips","cold drink","gummy bears","nachos","rock candy")
# for i,e in enumerate(snacks):
#     print(i+1,e)
#four topics inside object orieted programming:1.inheritence:-it lets one class reuse and extend another class.
#                                              2.encapsulation:-it keeps an abojects data bundled safely inside it.
#                                              3.polymorphism:-it lets same method behave differently for different objects.
#                                              4.abstraction:-it hides away complicated details behind a simple interface.
#activities:
# String Upper Case
# Outline:
# Write a program to create a class IOString which consists of a constructor that gives a default value to variable str1. Next up create a method that gets a string as input from the user. Create another method that will print the string in the upper case. Next up create an object and call methods to get everything implemented.
#solutions:
class IOString:
    def __init__(self):
        self.str1 = ""
    def get_string(self):
        self.str1 = input("what is the string?")
    def print_string(self):
        print("result is: ",self.str1.upper())
iosstring1 = IOString()
iosstring1.get_string()
iosstring1.print_string()
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/More_on_Object-Oriente
# d_Programming_bpc-96fc.zip
# Employee in and Out
# Outline:
# Write a program to create a class with the named employee and create a constructor and destructor. Then, 
# write a function to create an object for that class and delete the object. Make sure you call the function to get everything implemented!
#solution:
class employee:
    def __init__(self):
        print("employee created")
    def __del__(self):
        print("destructer called")
def make():
    print("making object")
    object1 = employee()
    print("function end")
    return object1
object1 = make()
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/More_on_Object-Oriented_
# Programming_bpc-96fc.zip
# Pair of Elements
# Outline:
# Write a Python program to create a class that will find the numbers in the tuple that add up to a sum and
#  return the position of elements. The value of the sum can be taken as input from the user. Tuple - (10,20,30,40,50,60,70)
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/More_on_Object-Oriented
# _Programming_bpc-96fc.zip
#solution:
class AddTuple:
    def find(self, t, s):
        for i in range(len(t)):
            for j in range(i + 1, len(t)):
                if t[i] + t[j] == s:
                    return i, j
nums = (10, 20, 30, 40, 50, 60, 70)
target = int(input("Enter sum: "))
obj = AddTuple()
ans = obj.find(nums, target)
print("Positions:", ans)
