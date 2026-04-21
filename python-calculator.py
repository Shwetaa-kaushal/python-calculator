
def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b 

def divide(a,b):
    if b == 0 :
        return "cannot divide by zero."
    else:
        return a / b

while True:
        print("\n--- Simple Calculator ---")      

        num1 = int(input("Enter 1st number:"))
        num2 = int(input("Enter 2nd number:"))

        print("Choose Operation: ")
        print("1. Addition ")
        print("2. Subtraction ")
        print("3. Multiplication ")
        print("4. Division ")
        print("5. Exit")

        choice = int(input("Choose a number to perform  operation (1/2/3/4) :"))

        if choice == 1:
            print("Result :", add(num1,num2))

        elif choice == 2:
            print("Result :",subtract(num1,num2))

        elif choice == 3:
            print("Result :",multiply(num1,num2))

        elif choice == 4:
            print("Result :",divide(num1,num2))

        elif choice == 5:
            print("Exiting Calculator...")
            break

        else:
            print("Invalid choice.Try again..")