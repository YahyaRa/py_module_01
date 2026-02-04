#!/usr/bin/env python3.10

class Plants:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


print("=== Garden Plant Registry ===")
Plant1 = Plants("Rose", 25, 30)
print(Plant1.name + ":", str(Plant1.height) + "cm, ", str(Plant1.age) + " days old")
Plant2 = Plants("Sunflower", 80, 45)
print(Plant2.name + ":", str(Plant2.height) + "cm, ", str(Plant2.age) + " days old")
Plant3 = Plants("Cactus", 15, 120)
print(Plant3.name + ":", str(Plant3.height) + "cm, ", str(Plant3.age) + " days old")