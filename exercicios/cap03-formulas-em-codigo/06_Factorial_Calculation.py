def factorial(n):
    
    # Returns 1 if n is 0, since the factorial of 0 is defined as 1
    # Otherwise, returns n multiplied by the factorial of n-1 (recursive call),
    # which effectively builds the product n * (n-1) * (n-2) * ... * 1
    return 1 if n == 0 else n * factorial(n - 1)

num = int(input("Enter a number: "))

print("Factorial:", factorial(num))