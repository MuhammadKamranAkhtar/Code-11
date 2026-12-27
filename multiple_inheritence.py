class Employee:
    company = "Google"
    name = "Walid"
    salary = "29000000"
    def show(self):
        print(f"the name is {self.name} and the salary is {self.salary}")

class coder:
    language = "Python"
    def printlanguages(self):
        print(f"out of all the languages here is your langauge: {self.language}")

class Programmer(Employee, coder):
    company = "BMW"
    def showlanguage(self):
        print(f"the name is {self.name} and he is good with {self.language} language")


a = Employee()
b = Programmer()

b.show()
b.printlanguages()
b.showlanguage()
