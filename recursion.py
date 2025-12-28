def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursion_menu():
    while True:
        print("\n--- Recursion Operations ---")
        print("1. Factorial")
        print("2. Fibonacci")
        print("0. Back")

        choice = input("Choose operation: ")

        if choice == '1':
            n = int(input("Enter a number: "))
            print("Factorial:", factorial(n))
        elif choice == '2':
            n = int(input("Enter number of terms: "))
            print("Fibonacci series:")
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()
        elif choice == '0':
            break
        else:
            print("Invalid choice.")
