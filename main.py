def print_result(operation, result, is_unary=False):
    print("\n--- Result ---")
    if is_unary:
        print(f"{operation} result: {result} (Decimal) | {bin(result)} (Binary)")
    else:
        print(f"{operation} result: {result} (Decimal) | {bin(result)} (Binary)")
    print("------------------\n")


def bitwise_operations():
    while True:
        print("Bitwise Operation Menu")
        print("1. AND (&)")
        print("2. OR (|)")
        print("3. XOR (^)")
        print("4. NOT (~)")
        print("5. Left Shift (<<)")
        print("6. Right Shift (>>)")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '7':
            print("Exiting the program. Goodbye!")
            break

        if choice in ['1', '2', '3']:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))

            if choice == '1':
                result = a & b
                print_result("AND", result)
            elif choice == '2':
                result = a | b
                print_result("OR", result)
            elif choice == '3':
                result = a ^ b
                print_result("XOR", result)

        elif choice == '4':
            a = int(input("Enter an integer: "))
            result = ~a
            print_result("NOT", result, is_unary=True)

        elif choice == '5':
            a = int(input("Enter integer to shift: "))
            shift = int(input("Enter number of positions to shift left: "))
            result = a << shift
            print_result("Left Shift", result)

        elif choice == '6':
            a = int(input("Enter integer to shift: "))
            shift = int(input("Enter number of positions to shift right: "))
            result = a >> shift
            print_result("Right Shift", result)

        else:
            print("Invalid choice. Please select from 1 to 7.")

        input("Press Enter to continue...\n")


# Run the program
if __name__ == "__main__":
    bitwise_operations()
