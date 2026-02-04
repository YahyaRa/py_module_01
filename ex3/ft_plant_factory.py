#!/usr/bin/env python3.10

class Plants:
    def __init__(self, name , height, age):
        self.name = name
        self.height = height
        self.age = age
        self.counter = 0   

    def get_info(self, name , height, age):
        print(f"created: {name} ({height}cm, {age} days)")
        self.counter += 1



print("=== Plant Factory Output ===") 
plant1 = Plants(0, 0, 0)
plant1.get_info("Rose", 25, 30)
plant1.get_info("Oak", 200, 365)
plant1.get_info("Cactus", 5, 90)
plant1.get_info("Sunflower", 80, 45)
plant1.get_info("Fern", 15, 120)
print("")
print(f"Total plants created: {plant1.counter}")