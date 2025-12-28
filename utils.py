def get_int_array():
    user_input = input("Enter elements separated by space: ").strip()
    if not user_input:
        return []

    try:
        return list(map(int, user_input.split()))
    except ValueError:
        print("Please enter only integers.")
        return []
    
def get_int(prompt="Enter a number: "):
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid integer input.")
        return None

def get_string(prompt="Enter a string: "):
    s = input(prompt)
    if not s:
        print("Empty string entered.")
        return None
    return s

