class Animal:
    def is_alive(self):
        return True

class Dog(Animal):
    def sound(self):
        return "Woof!"

d = Dog()
print(d.sound(), d.is_alive())
