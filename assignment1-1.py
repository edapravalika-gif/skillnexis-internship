def celsius_to_fahrenheit(degree):
        fahrenheit=(degree * 9/5)+32
        return fahrenheit
def fahrenheit_to_celsius(degree):
        celsius=(degree - 32)*5/9
        return celsius

print("Welcome to Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")


choice = int(input("Enter your choice: "))
degree = float(input("Enter temperature: "))

if choice==1:
    result=celsius_to_fahrenheit(degree)
    print(result)
elif choice==2:
    result=fahrenheit_to_celsius(degree)
    print(result)
else:
    print("invalid choice")
