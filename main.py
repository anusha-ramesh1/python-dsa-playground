from arrays import array_menu
from strings import string_menu
from recursion import recursion_menu
from hashing import hashing_menu

def main_menu():
    while True:
        print("\n=== Python DSA Playground ===")
        print("1. Array Operations")
        print("2. String Operations")
        print("3. Recursion")
        print("4. Hashing (Dictionary)")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            array_menu()
        elif choice == '2':
            string_menu()
        elif choice == '3':
            recursion_menu()
        elif choice == '4':
            hashing_menu()
        elif choice == '0':
            print("Exiting DSA Playground. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main_menu()
