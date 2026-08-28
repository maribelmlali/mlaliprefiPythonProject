class Vehicle:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount

       

class Motorcycle(Vehicle):
    def design (self,color, engine, model)
        self.color = color
        self.engine = engine
        self.model = model

    def wheelie(self):
        print(self.brand, "pops a wheelie!")

    def describe(self):
        print(f"This is a {self.color} {self.brand} {self.model} with a {self.engine} engine.")    


m = Motorcycle("Yamaha",)
m.accelerate (40)       
m.wheelie()
print(m.speed)