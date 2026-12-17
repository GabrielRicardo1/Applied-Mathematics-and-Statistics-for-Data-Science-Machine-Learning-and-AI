def is_prime(num):
    
    # Checks if the number is less than 2, since numbers smaller than 2 are not prime
    if num < 2:
        return False
    
    # Iterates from 2 up to the square root of the number (rounded up).
    # This optimization works because if a number has a divisor greater than its square root,
    # it must also have a divisor smaller than the square root.
    for i in range(2, int(num**0.5) + 1):
        
        # If num is divisible by i, then it is not a prime number
        if num % i == 0:
            return False
    
    # If the loop finishes without finding divisors, the number is prime
    return True

number = int(input("Enter a number: "))

print("The number is prime!" if is_prime(number) else "The number is not prime!")