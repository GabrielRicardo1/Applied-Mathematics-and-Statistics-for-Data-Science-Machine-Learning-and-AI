def convert_currency(value, exchange_rate):
    
    # Multiplies the value in the original currency by the exchange rate
    # to obtain the value in the converted currency
    return value * exchange_rate

value = float(input("Enter the value in the original currency: "))
exchange_rate = float(input("Enter the exchange rate: "))

print("Converted value:", convert_currency(value, exchange_rate))