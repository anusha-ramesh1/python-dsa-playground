from utils import get_int_array
def reverse_array():
    arr = get_int_array()
    if not arr:
        return
    arr.reverse()
    print("Reversed array:", arr)


def find_max_min():
    arr = get_int_array()
    if not arr:
        return
    print("Maximum:", max(arr))
    print("Minimum:", min(arr))


def array_menu():
    while True:
        print("\n--- Array Operations ---")
        print("1. Reverse Array")
        print("2. Find Max and Min")
        print("0. Back")

        choice = input("Choose operation: ")

        if choice == '1':
            reverse_array()
        elif choice == '2':
            find_max_min()
        elif choice == '0':
            break
        else:
            print("Invalid choice.")
