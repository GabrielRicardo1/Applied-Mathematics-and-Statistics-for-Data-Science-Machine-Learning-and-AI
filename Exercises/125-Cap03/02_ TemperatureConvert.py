# Multiplies the temperature in Celsius by 9/5 and adds 32 to convert it to Fahrenheit
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

# Subtracts 32 from the temperature in Fahrenheit and multiplies by 5/9 to convert it to Celsius
def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

temp = float(input("Enter the temperature: "))
scale = input("Enter the scale (C for Celsius, F for Fahrenheit): ")

if scale.upper() == 'C':
    # If it is Celsius, converts the temperature to Fahrenheit and prints the result
    print("Temperature in Fahrenheit:", celsius_to_fahrenheit(temp))
else:
    # If it is not Celsius (assuming Fahrenheit), converts the temperature to Celsius and prints the result
    print("Temperature in Celsius:", fahrenheit_to_celsius(temp))