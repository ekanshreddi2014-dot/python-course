#encapsualtion:it s a method of keeping data and the ethod in a single class and protecting the data.ther are two methods with encapsulations:- 1. setter:-setter is a method that changes a private value.
#                2. getter:-it is a method that reads a private value
#private attribute:information that be meant to be kept secret inside the class.we need to place two underscores before the name of the attribute supposed to be kept secret.
#example:
# class piggy_bank:
#     def __init__(self):
#         self.__money = 100
#     def set_money(self,new_amount):
#         if new_amount >= 0:
#             self.__money = new_amount
#             print("money updated to ",new_amount)
#         else:
#             print("it can t be negative")
#     def show_money(self):
#         print("you have ",self.__money," rupees")
# obj1 = piggy_bank()
# obj1.set_money(200)
# obj1.show_money()
# print(obj1.__money)
#special function:special functions are methods whose names starts and ends with __ .like init and str.
#example:
class dog:
    def __init__(self,name):
        self.name = name
    def __str__(self):
      return "dog's name "+self.name
obj1 = dog("sandy")
print(obj1)
#activities:
# Keep It Private!
# Outline:
# Write a program to create a class with following variables and methods - 1. Private variable named privateVar that contains an integer value 2. Create a private function privMeth that prints a message 3. Create a function hello that prints the value of privateVar 4. Create an object for the class and call all the functions.
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/Encapsulation_and_Special_Functions_bpc-c141.zip
# Computer Price
# Outline:
# Write a program to create a class Computer with a private attribute max_price and methods sell(to display) the selling price and setmaxprice(change the private attribute max_price). Now create an object for the class Computer. Try changing the value of max price and use the sell function to display the updated price. Use a setter function to update the value and again display the price.
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/Encapsulation_and_Special_Functions_bpc-c141.zip
# Point Function
# Outline:
# Write a program to create a class Point that consists of a constructor to set coordinates equal to x and y. Also, it consists of a function that returns the coordinates in Point format. Create an object passing the coordinates and print the Point.
# Project:
# https://codingal.s3.ap-south-1.amazonaws.com/media/blackops/lesson-plan-assets/Encapsulation_and_Special_Functions_bpc-c141.zip
#solution1:
class activity_1:
   __PrivateVar = 10
   def __PrivMeth(self):
      print("hello this is activity 1")
   def hello(self):
      print(activity_1.__PrivateVar)
pv1 = activity_1()
pv1.hello()
#colution2:

       
  
   