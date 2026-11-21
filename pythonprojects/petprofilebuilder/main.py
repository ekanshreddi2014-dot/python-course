class pet:
    print("hi i am a pet profile builder class")
pet_profile = pet()
class petprofile:
    category = pet
    def __init__(self,name,age,favourite_food,animal_type):
        self.name = name
        self.age = age
        self.favourite_food = favourite_food
        self.animal_type = animal_type
pet1 = petprofile("tom",10,"fish","cat")
pet2 = petprofile("jerry",8,"cheese","rat")
print("the category is: ",pet1.category)
print(pet1.name,pet1.age,pet1.favourite_food,pet1.animal_type)
print(pet2.name,pet2.age,pet2.favourite_food,pet2.animal_type)