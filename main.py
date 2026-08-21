print("="*50)
print("                Welcome in Calculator")
print("="*50)
print("Choose an option:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit")

def addition():
    num1= int(input("Enter first number: "))
    num2= int(input("Enter second number: "))
    return num1+num2
def subtraction():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    return num1-num2
def multiplication():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    return num1*num2
def division():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    return num1/num2

while True:
    try:
        print("-"*50)
        user_input=int(input("Enter a Option number: "))
    except:
        print("ValueError")

    if user_input == 1:
        print(addition())

    elif user_input == 2:
        print(subtraction())

    elif user_input == 3:
        print(multiplication())

    elif user_input == 4:
        print(division())

    elif user_input == 5:
        print("Thank you for using this program")
        break
    else:
        print("Invalid option")


