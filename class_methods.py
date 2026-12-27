class Employee:
    a = 8

    @classmethod
    def show(cls):
        print(f"the class value of a is {cls.a}")

e = Employee()
e.a = 45

e.show()
