def solve_linear(a, b):
    
    # if 'a' is zero indicates a degenerate linear equation
    if a == 0:
        
        # If 'b' is also zero, the equation is indeterminate with infinite solutions;
        # otherwise, it is a contradiction and has no solution
        return "No solution" if b != 0 else "Infinite solutions"
    
    # If 'a' is not zero, solves the linear equation ax + b = 0 and returns the solution x = -b/a
    return -b / a

a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))

print("Equation solution:", solve_linear(a, b))