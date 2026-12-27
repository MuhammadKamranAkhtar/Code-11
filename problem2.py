class animals:
    pass


class pet(animals):
    pass


class dog(pet):
    @staticmethod
    def bark():
        print("Bow","Bow")

d = dog()

d.bark()