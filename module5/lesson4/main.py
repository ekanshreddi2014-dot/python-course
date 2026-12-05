#encapsualtion:it s a method of keeping data and the ethod in a single class and protecting the data.ther are two methods with encapsulations:- 1. setter:-setter is a method that changes a private value.
#                2. getter:-it is a method that reads a private value
#private attribute:information that be meant to be kept secret inside the class.we need to place two underscores before the name of the attribute supposed to be kept secret.
#example:
class piggy_bank:
    def __init__(self):
        self.__money = 100
    def set_money(self,new_amount):
        if new_amount >= 0:
            self.__money = new_amount
            print("money updated to ",new_amount)
        else:
            print("it can t be negative")
    def show_money(self):
        print("you have ",self.__money," rupees")
obj1 = piggy_bank()
obj1.set_money(200)
obj1.show_money()
print(obj1.__money)
