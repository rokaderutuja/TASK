class Car:
    name = "XUV-300"
    brand = "Mahindra"
    color = "black"

    # methods
    def driving(self):
        print("I am driving")

    def sitting(self):
        print("I am sitting")

    def speed(self):
        print("Speed of car")


# object creation
c = Car()

print(c.name)
print(c.brand)
print(c.color)

c.driving()
c.sitting()
c.speed()
