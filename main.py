class Animal:
    kingdom = "Animals"
    planet = "Earth"

    def __init__(self, name, color, weight, age):
        self.name = name
        self.color = color
        self.weight = weight
        self.age = age

    def show_animal(self):
        print(f"""
Name: {self.name}
Color: {self.color}
Weight: {self.weight} kg
Age: {self.age}
Kingdom: {Animal.kingdom}
Planet: {Animal.planet}
""")

    def change_weight(self, new_weight):
        self.weight = new_weight


animal1 = Animal("Lion", "Yellow", 190, 5)
animal2 = Animal("Tiger", "Orange", 220, 4)
animal3 = Animal("Elephant", "Gray", 5000, 10)

print("=== OLD ANIMAL DATA ===")
animal1.show_animal()
animal2.show_animal()
animal3.show_animal()

animal1.change_weight(200)
animal2.change_weight(230)
animal3.change_weight(5200)

print("=== NEW ANIMAL DATA ===")
animal1.show_animal()
animal2.show_animal()
animal3.show_animal()
