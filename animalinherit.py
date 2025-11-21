class Animal:
    def __init__(self, s):
        self.s = s

    def sound(self):
        print(f"sound of animal is {self.s}")

class Dog(Animal):
    def __init__(self):
        super().__init__("woof woof")   # default sound for Dog

class Cat(Animal):
    def sound(self):
        print("Cat says meow")         # override method completely

d = Dog()
d.sound()   # sound of animal is woof woof

c = Cat("ignored")
c.sound()   # Cat says meow
