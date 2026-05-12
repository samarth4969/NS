# Secure Password Generator

import secrets
import string

# Function to generate password
def generate_password(length):

    # Minimum password length check
    if length < 4:
        raise ValueError("Password length must be at least 4")

    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    # Combine all characters
    all_chars = lowercase + uppercase + digits + special

    # Add at least one character from each type
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    # Add remaining random characters
    for i in range(length - 4):
        password.append(secrets.choice(all_chars))

    # Shuffle password characters
    secrets.SystemRandom().shuffle(password)

    # Convert list into string
    return ''.join(password)

# Main function
def main():

    print("=" * 40)
    print("SECURE PASSWORD GENERATOR")
    print("=" * 40)

    try:
        # User input
        length = int(input("Enter password length (min 4): "))

        # Generate password
        password = generate_password(length)

        # Display password
        print("\nGenerated Password:")
        print(password)

    except ValueError as e:
        print("Error:", e)

# Run program
if __name__ == "__main__":
    main()