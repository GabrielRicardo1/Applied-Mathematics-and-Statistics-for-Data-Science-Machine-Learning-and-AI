a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Calculate the discriminant
d = (b**2) - (4*a*c)

# Analyze the discriminant
if d > 0:
    print("Two distinct real roots.")
elif d == 0:
    print("One real double root.")
else:
    print("No real roots.")