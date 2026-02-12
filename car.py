#car=colorengine,brand
class Car:
    def __init__(self,brand,color,engine):
        self.brand=brand
        self.color=color
        self.engine=engine
    #returns a readable  string when you print the object
    def __str__(self):
        return f'{self.brand}:{self.color}:{self.engine}'
    def display_info(self):
        return f'The car is {self.brand} in {self.color} color'

#creating an object
car1=Car('bmw',"white",3000)
#another object
car2=Car('Toyota',"black",9000)
#accessing the object attributes
print(car1.brand)
print(car1.engine)
print(car2.brand)
print(car2.color)
#calling the display info()
print(car1.display_info())
print(car2.display_info())
print(car2)