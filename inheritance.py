class Employee:
    company = "Google"
    def show(self):
        print(f"the name is {self.name} and the salary is {self.salary}")


class Programmer(Employee):
    company = "BMW"

    def showLanguage(self):
        print(f"the name is {self.name} and he is good with {self.language} language")


a = Employee()
b = Programmer()
print(a.company, b.company)
