# Day 2: Currency Converter 
INR = float(input("INR amount: "))
currency = input("USD or EUR? ")

if currency == "USD":
    converted = INR / 83
    print("Converted:", round(converted, 2), "USD")
else:
    converted = INR / 91
    print("Converted:", round(converted, 2), "EUR")

