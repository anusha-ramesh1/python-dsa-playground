def check_palindrome():
    s = input("Enter a string: ")
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")


def char_frequency():
    s = input("Enter a string: ")
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    print("Character Frequency:", freq)


def string_menu():
    while True:
        print("\n--- String Operations ---")
        print("1. Check Palindrome")
        print("2. Character Frequency")
        print("0. Back")

        choice = input("Choose operation: ")

        if choice == '1':
            check_palindrome()
        elif choice == '2':
            char_frequency()
        elif choice == '0':
            break
        else:
            print("Invalid choice.")
