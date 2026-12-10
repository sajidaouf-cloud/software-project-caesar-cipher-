"""Substitution (Caesar) Encryption System"""


def shift(text, key):
    """Shift every English letter by `key`; everything else stays unchanged."""
    result = []
    for ch in text:
        if ch.isascii() and ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            ch = chr((ord(ch) - base + key) % 26 + base)
        result.append(ch)
    return "".join(result)


def encrypt(text, key):
    return shift(text, key)


def decrypt(text, key):
    return shift(text, -key)


def valid_message(text):
    return text.strip() != ""


def valid_key(value):
    """Return True only for an integer from 1 to 25 (rejects 0, negatives, letters)."""
    value = value.strip()
    return value.isascii() and value.isdigit() and 1 <= int(value) <= 25


def ask_message():
    while True:
        text = input("Enter the message: ")
        if valid_message(text):
            return text
        print("Error: the message must not be empty. Try again.")


def ask_key():
    while True:
        value = input("Enter the key (1-25): ")
        if valid_key(value):
            return int(value)
        print("Error: the key must be an integer between 1 and 25. Try again.")


def main():
    while True:
        print("\n1. Encrypt a message\n2. Decrypt a message\n3. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print("Encrypted message:", encrypt(ask_message(), ask_key()))
        elif choice == "2":
            print("Original message:", decrypt(ask_message(), ask_key()))
        elif choice == "3":
            break
        else:
            print("Error: please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
