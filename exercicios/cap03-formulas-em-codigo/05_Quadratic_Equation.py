import cmath

def quadratic_roots(a, b, c):
    
    # Calculates the discriminant (delta) of the quadratic equation using the formula delta = b^2 - 4ac
    # cmath.sqrt is used to handle square roots of negative numbers (complex numbers)
    delta = cmath.sqrt(b**2 - 4*a*c)

    # Calculates the first root (x1) of the quadratic equation using the formula x = (-b + sqrt(delta)) / 2a
    x1 = (-b + delta) / (2*a)

    # Calculates the second root (x2) of the quadratic equation using the formula x = (-b - sqrt(delta)) / 2a
    x2 = (-b - delta) / (2*a)
    return (x1, x2)

a = float(input("Enter the value of a: "))

b = float(input("Enter the value of b: "))

c = float(input("Enter the value of c: "))

print("The roots of the equation are:", quadratic_roots(a, b, c))