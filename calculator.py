import sys

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    print("--- Python Simple Calculator ---")
    
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")
    
    print("\nSelect operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    
    choice = input("\nEnter choice (1/2/3/4 or symbol): ").strip()
    
    try:
        if choice in ('1', '+'):
            result = add(num1, num2)
            op = "+"
        elif choice in ('2', '-'):
            result = subtract(num1, num2)
            op = "-"
        elif choice in ('3', '*'):
            result = multiply(num1, num2)
            op = "*"
        elif choice in ('4', '/'):
            result = divide(num1, num2)
            op = "/"
        else:
            print("Invalid operation choice.")
            return

        print(f"\nResult: {num1} {op} {num2} = {result}")
        
    except ValueError as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()
