import math

def scientific_calculator():
    print("=== Scientific Calculator ===")
    print("Available operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (x^y)")
    print("6. Square root (√x)")
    print("7. Logarithm (log base 10)")
    print("8. Natural Logarithm (ln)")
    print("9. Trigonometric (sin, cos, tan)")
    print("10. Exit")

    while True:
        choice = input("\nEnter operation number (1-10): ")

        if choice == "1":
            a, b = map(float, input("Enter two numbers separated by space: ").split())
            print("Result:", a + b)

        elif choice == "2":
            a, b = map(float, input("Enter two numbers separated by space: ").split())
            print("Result:", a - b)

        elif choice == "3":
            a, b = map(float, input("Enter two numbers separated by space: ").split())
            print("Result:", a * b)

        elif choice == "4":
            a, b = map(float, input("Enter two numbers separated by space: ").split())
            if b == 0:
                print("Error: Division by zero")
            else:
                print("Result:", a / b)

        elif choice == "5":
            a, b = map(float, input("Enter base and exponent separated by space: ").split())
            print("Result:", math.pow(a, b))

        elif choice == "6":
            a = float(input("Enter a number: "))
            if a < 0:
                print("Error: Cannot take square root of negative number")
            else:
                print("Result:", math.sqrt(a))

        elif choice == "7":
            a = float(input("Enter a number: "))
            if a <= 0:
                print("Error: Logarithm only defined for positive numbers")
            else:
                print("Result:", math.log10(a))

        elif choice == "8":
            a = float(input("Enter a number: "))
            if a <= 0:
                print("Error: Logarithm only defined for positive numbers")
            else:
                print("Result:", math.log(a))

        elif choice == "9":
            angle = float(input("Enter angle in degrees: "))
            rad = math.radians(angle)
            print(f"sin({angle}) = {math.sin(rad)}")
            print(f"cos({angle}) = {math.cos(rad)}")
            print(f"tan({angle}) = {math.tan(rad)}")

        elif choice == "10":
            print("Exiting Scientific Calculator. Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    scientific_calculator()
