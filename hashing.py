from utils import get_string

def word_frequency():
    s = get_string("Enter a sentence: ")
    if s is None:
        return
    
    words = s.split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    print("Word Frequency:", freq)


def hashing_menu():
    while True:
        print("\n--- Hashing (Dictionary) ---")
        print("1. Word Frequency")
        print("0. Back")

        choice = input("Choose operation: ")

        if choice == '1':
            word_frequency()
        elif choice == '0':
            break
        else:
            print("Invalid choice.")
