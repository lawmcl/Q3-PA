from pyscript import document

fahrenheit = float(input("Enter temperature in Fahrenheit: "))

celsius = (fahrenheit - 32) * 5 / 9

print("Temperature in Celsius:", float(celsius))

if celsius >= 37.8:
    print("The temperature indicates a fever.")
else:
    print("The temperature does not indicate a fever.")
