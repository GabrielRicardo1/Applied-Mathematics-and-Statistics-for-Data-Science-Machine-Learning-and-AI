# Compound Interest Calculation

def compound_interest(capital, rate, years):
    
    # Calculates the final amount using the compound interest formula: M = C * (1 + r)^t
    # where M is the final amount, C is the initial capital, r is the interest rate, and t is the time in years
    return capital * (1 + rate) ** years

capital = float(input("Enter the initial capital: "))

# Asks the user to enter the annual interest rate (in decimal form) and converts
# the input to a floating-point number
# For example, a rate of 5% should be entered as 0.05
rate = float(input("Enter the annual interest rate (in decimal): "))

years = int(input("Enter the number of years: "))

# Prints the final amount after the specified period by calling the compound_interest
# function with the values of capital, rate, and years
print("Final amount:", compound_interest(capital, rate, years))