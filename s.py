class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age


e1 = Person("Sandesh", 23)

print(e1.name)
print(e1.age)

e_age = e1.get_age()