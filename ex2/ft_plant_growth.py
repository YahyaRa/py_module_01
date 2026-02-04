#!/usr/bin/env python3.10

class Plants:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.current_age = age
    def grow(self, weeks):
        self.height += 6 * weeks
    def age(self, days):
        self.current_age += days
    def get_info(self):
        return f"{self.name}: {self.height}cm, {self.current_age} days old"
    

Plant1 = Plants("Rose", 25, 30)
print("=== Day 1 ===")
print(Plant1.get_info())
Week = 2
Plant1.grow(Week)
day = Week * 7
Plant1.age(day - 1)
print("=== Day %d ===" % (day))
print(Plant1.get_info())
print("Growth this week: +" + str(6 * Week) + "cm")
