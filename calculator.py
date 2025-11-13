def add(x, y):
    """Add two numbers"""
    return x + y

def subtract(x, y):
    """Subtract two numbers"""
    return x - y

def multiply(x, y):
    """Multiply two numbers"""
    return x * y

def divide(x, y):
    """Divide two numbers"""
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def power(x, y):
    """Raise x to the power of y"""
    return x ** y

def modulus(x, y):
    """Get remainder of x divided by y (uses integer conversion for typical behavior)"""
    # Note: Using int() for typical modulus behavior. Remove if floating-point modulus is strictly needed.
    x_int = int(x)
    y_int = int(y)
    
    if y_int == 0:
        raise ValueError("Cannot perform modulus with zero!")
    return x_int % y_int

def get_number(p):
    """Get a valid number from user with error handling"""
    while True:
        try:
            return float(input(p))
        except ValueError:
            print(" Invalid input! Please enter a valid number.")

def calculator():
    """Main calculator function (FIXED: Removed redundant exit prompt)"""
    print("=" * 50)
    print(" SIMPLE CLI CALCULATOR")
    print("=" * 50)
    
    while True:
        print("\n Select operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (^)")
        print("6. Modulus (%)")
        print("7. Exit")
        print("-" * 50)
        
        choice = input("Enter choice (1-7): ").strip()
        
        # Exit option
        if choice == '7':
            print("\n Thank you for using the calculator! Goodbye!")
            break
        
        # Validate choice
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print(" Invalid choice! Please select 1-7.")
            continue
        
        # Get numbers from user
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        
        # Perform calculation with error handling
        try:
            if choice == '1':
                result = add(num1, num2)
                operation = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "/"
            elif choice == '5':
                result = power(num1, num2)
                operation = "^"
            elif choice == '6':
                result = modulus(num1, num2)
                operation = "%"
            
            # Display result
            print(f"\n Result: {num1} {operation} {num2} = {result}")
            
        except ValueError as e:
            print(f"\n Error: {e}")
        except Exception as e:
            print(f"\n An unexpected error occurred: {e}")
            
        # Separator for the next operation loop
        print("\n" + "=" * 50) 

# Run the calculator
if __name__ == "__main__":
    calculator()