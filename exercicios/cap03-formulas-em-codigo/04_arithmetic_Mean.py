def arithmetic_mean(numbers):
    
    # Calculates the arithmetic mean of a list of numbers by summing all elements in the list (sum(numbers))
    # and dividing by the total number of elements (len(numbers))
    return sum(numbers) / len(numbers)

# splits the input string into individual elements using split(),
# and converts each element to a float, creating a list of numbers
numbers = [float(n) for n in input("Enter a list of numbers separated by spaces: ").split()]

# Prints the arithmetic mean of the list of numbers by calling the arithmetic_mean function
print("Arithmetic mean:", arithmetic_mean(numbers))