def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Zero se divide nahi ho sakta"
    else:
        return a / b

def calculator():
    print("Simple Calculator")
    a = float(input("Pehla number: "))
    b = float(input("Doosra number: "))
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = input("Choice karo (1/2/3/4): ")

    if choice == "1":
        print("Answer: " + str(add(a, b)))
    elif choice == "2":
        print("Answer: " + str(subtract(a, b)))
    elif choice == "3":
        print("Answer: " + str(multiply(a, b)))
    elif choice == "4":
        print("Answer: " + str(divide(a, b)))
    else:
        print("Wrong choice!")

calculator()
