import math

# Ask the user to enter the initial investment value
initial_value = float(input("Enter the initial investment value: "))

# Ask the user to enter the annual interest rate (in decimal form)
interest_rate = float(input("Enter the annual interest rate (in decimal): "))

# Calculate the time required to double the investment
time = math.log(2) / math.log(1 + interest_rate)

# Print the result
print(f"The approximate time to double the investment is {time:.2f} years.")