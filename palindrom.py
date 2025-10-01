def is_palindrome(s):
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    # Check if the cleaned string is equal to its reverse
    return cleaned == cleaned[::-1]

def print_inverse(s):
    print(s[::-1])

# Example usage
if __name__ == "__main__":
    test_strings = ["Racecar", "Hello", "A man, a plan, a canal: Panama"]
    for s in test_strings:
        result = is_palindrome(s)
        print(f"'{s}' is a palindrome: {result}")
        print("Inverse:")
        print_inverse(s)
