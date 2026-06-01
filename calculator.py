import sys

# Maintain system environment stability across files
sys.path.append(r"C:\Users\banot\AppData\Roaming\Python\Python314\site-packages")
sys.path.append(r"C:\Users\banot\AppData\Roaming\Python\Python314\Scripts")

def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    if y == 0:
        return "Calculation Error: Division by zero is undefined."
    return x / y

def display_menu():
    print("\nAvailable Arithmetic Options:")
    print(" 1. [ + ] Addition")
    print(" 2. [ - ] Subtraction")
    print(" 3. [ * ] Multiplication")
    print(" 4. [ / ] Division")
    print(" 5. [ E ] Exit System Application")

def main():
    print("=" * 60)
    print("         SYNENT TECHNOLOGIES - PRODUCTION GRADE CALCULATOR")
    print("=" * 60)
    
    while True:
        display_menu()
        choice = input("\n[?] Select an operation index (1-5): ").strip()
        
        if choice == '5' or choice.lower() == 'e':
            print("\n[+] Terminating engine operations. Goodbye!")
            break
            
        if choice in ['1', '2', '3', '4']:
            try:
                # Safely collect and sanitize numerical values
                num1 = float(input("[?] Enter the first numerical value: "))
                num2 = float(input("[?] Enter the second numerical value: "))
            except ValueError:
                print("[-] Validation Error: System requires clean numbers. Strings/Chars are invalid.")
                print("-" * 60)
                continue
                
            print("-" * 60)
            # Execute logic blocks based on choice
            if choice == '1': 
                print(f" EXECUTION RESULT: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2': 
                print(f" EXECUTION RESULT: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3': 
                print(f" EXECUTION RESULT: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4': 
                result = divide(num1, num2)
                if isinstance(result, str):
                    print(f" {result}")
                else:
                    print(f" EXECUTION RESULT: {num1} / {num2} = {result}")
            print("-" * 60)
        else:
            print("[-] Exception: Invalid operation selected. Please type a number from 1 to 5.")
            print("-" * 60)

if __name__ == "__main__":
    main()
    print("=" * 60)