#Python temperature converter

unit = input("Enter a temperature unit in Celsius, Fahrenheit or Kelvin(C/F/K): ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    Fahrenheit = (temp * 9 / 5) + 32
    Kelvin = temp + 273.15
    print(f"A temperatura é {round(Fahrenheit, 2)} F e {round(Kelvin, 2)} K")
elif unit == "F":
    Celsius = ((temp -32) * 5)/9
    Kelvin = Celsius + 273.15
    print(f"A temperatura é {round(Celsius,2)} C e {round(Kelvin, 2)} K")
elif unit == "K":
    Celsius = temp - 273.15
    Fahrenheit = Celsius * 1.8 + 32
    print(f"A temperatura é {round(Celsius, 2)} C e {round(Fahrenheit, 2)} F")
else:
    print(f"{unit} is not valid.")
