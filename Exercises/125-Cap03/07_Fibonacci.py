def fibonacci(n):
    
    # Initializes the first two variables, a and b, which store the first two numbers
    # of the Fibonacci sequence
    a, b = 0, 1

    # A loop that iterates n times to generate n terms of the sequence
    for _ in range(n):
        
        # Generates the current value of a, which is a term of the Fibonacci sequence
        yield a

        # Updates the values of a and b for the next two terms in the sequence
        # a receives the current value of b, and b receives the sum of the previous values of a and b
        a, b = b, a + b

n = int(input("Enter the number of terms in the Fibonacci sequence: "))

print("Fibonacci sequence:", list(fibonacci(n)))