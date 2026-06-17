class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        print(self.sound)


class Dog(Animal):
    def __init__(self, name, sound, owner):
        super().__init__(name, sound)
        self.owner = owner

    def speak(self):
        print("Kêu")
        super().speak()  

dog1 = Dog("Mực", "Gâu gâu", "An")
meo = Dog("Mi", "Meo meo", "An")
print(dog1.name)
dog1.speak()
print(meo.name)
meo.speak()