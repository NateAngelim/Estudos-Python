import math

radius = float(input("Please enter the radius of the circle: "))

area = math.pi * pow(radius, 2)

print(f"The area of the circle is {round(area, 2)}")

a = float(input("Enter side A: "))
b = float(input("Enter side B: "))

c = math.sqrt(a**2 + b**2)

print(f"The side C is {c}")
