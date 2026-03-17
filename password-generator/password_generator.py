import random
import string


def get_user_preferences():
    """Ask the user for password settings."""
    while True:
        try:
            length = int(input("How long should your password be? (8-64): "))
            if 8 <= length <= 64:
                break
            print("Please enter a number between 8 and 64.")
        except ValueError:
            print("That's not a valid number. Try again.")

    use_digits = input("Include numbers? (y/n): ").strip().lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").strip().lower() == "y"

    return length, use_digits, use_symbols


def generate_password(length, use_digits, use_symbols):
    """Build and return a random password."""
    characters = string.ascii_letters

    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = ""
    for _ in range(length):
        password += random.choice(characters)

    return password


def main():
    print("🔐 Password Generator")
    print("---------------------")

    length, use_digits, use_symbols = get_user_preferences()
    password = generate_password(length, use_digits, use_symbols)

    print(f"\n✅ Your password: {password}")
    print(f"   Length: {length} characters")


main()