import math

def area_circulo(radius):
    
    # Calculates the area of the circle using the formula area = π * radius^2
    # math.pi provides the value of π and radius ** 2 calculates the square of the radius
    return math.pi * radius ** 2

radius = float(input("Enter the radius of the circle: "))

print("Area of the circle:", area_circulo(radius))