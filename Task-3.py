# RANDOM PASSWORD GENERATOR

import random
import string


def generate_password(length):
    if length < 4:
        print("Password length should be at least 4.")
        return None

    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*")

    remaining = length - 4

    all_characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    password = [uppercase, lowercase, digit, special]

    for _ in range(remaining):
        password.append(random.choice(all_characters))

    random.shuffle(password)

    return "".join(password)


print("===== RANDOM PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length: "))

    password = generate_password(length)

    if password:
        print("\nGenerated Password:")
        print(password)

except ValueError:
    print("Please enter a valid number.")
