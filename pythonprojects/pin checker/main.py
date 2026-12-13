class bankaccount:
    def __init__(self, username, pin):
        self.username = username
        self.__pin = pin
    def status(self):
        print("owner:", self.username)
        print("pin is hidden inside the class.")
    def changepin(self, newpin):
        if len(newpin) == 4 and newpin.isdigit():
            self.__pin = newpin
            print("pin changed")
        else:
            print("invalid pin, must be 4 digits")
    def checkpin(self, inputpin):
        if inputpin == self.__pin:
            print("access granted")
        else:
            print("access denied")
    def __str__(self):
        return "account holder: " + self.username
acc1 = bankaccount("aarav", "4567")
print(acc1)
acc1.status()
acc1.__pin = "0000"
print("tried changing pin directly")
acc1.checkpin("0000")
acc1.checkpin("4567")
acc1.changepin("0000")
acc1.checkpin("0000")
