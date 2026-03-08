import cmath

# Coefficients of the quadratic equation ax² + bx + c = 0
a, b, c = 1, -5, 6

# Calculate the discriminant
d = (b**2) - (4*a*c)

# Calculate the two solutions
sol1 = (-b - cmath.sqrt(d)) / (2*a)
sol2 = (-b + cmath.sqrt(d)) / (2*a)

# Print the roots
print("The roots are {0} and {1}".format(sol1, sol2))