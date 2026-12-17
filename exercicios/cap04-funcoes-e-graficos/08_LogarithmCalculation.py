import math

# Ask the user to enter a number
num = float(input("Enter a number: "))

# Check if the number is positive
if num > 0:
    log_value = math.log10(num)
    print("Base-10 logarithm of {0} is {1}".format(num, log_value))
else:
    print("Logarithm is not defined for negative numbers or zero.")