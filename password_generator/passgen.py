import random
import string

# Uppercase, lowercase, digits (0-9) and symbols
UPPER = list(string.ascii_uppercase)
LOWER = list(string.ascii_lowercase)
DIGITS = list(string.digits)
SYMBOLS = list("!@#$%^&*-_+=/|?<>[]{}~`:;'\",.")
alphabet = UPPER + LOWER + DIGITS + SYMBOLS

MIN_LENGTH = 12
MAX_LENGTH = 128


def ask_int(prompt, minimum=None, maximum=None):
    """Ask until the user types a whole number in the allowed range."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Error: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"Error: the number must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"Error: the number must be at most {maximum}.")
        else:
            return value


def ask_yes_no(prompt):
    """Ask until the user answers yes or no (also accepts y/n, any case)."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Error: please answer yes or no.")


def password_generator():
    numcharacter = ask_int(
        f"How many characters do you want ({MIN_LENGTH}-{MAX_LENGTH})? ",
        MIN_LENGTH, MAX_LENGTH,
    )
    # Make sure every character type is included at least once
    password = [random.choice(UPPER), random.choice(LOWER),
                random.choice(DIGITS), random.choice(SYMBOLS)]
    password += [random.choice(alphabet) for _ in range(numcharacter - 4)]
    random.shuffle(password)
    return "".join(password)


def password_strength(checkpass):
    score = 0
    if len(checkpass) >= MIN_LENGTH:
        score += 1
    if any(c.isupper() for c in checkpass):
        score += 1
    if any(c.islower() for c in checkpass):
        score += 1
    if any(c.isdigit() for c in checkpass):
        score += 1
    if any(not c.isalnum() for c in checkpass):
        score += 1
    if score <= 2:
        return "weak"
    if score <= 4:
        return "medium"
    return "strong"


def check_password(strength):
    if strength != "strong":
        print("Your password is not strong enough, we will make one for you.")
        return False
    return True


def caesar_cipher(password):
    if not ask_yes_no("Do you want to apply a Caesar cipher to your password? (yes/no) "):
        return password
    shift = ask_int("Enter the shift number: ")
    encrypted_password = ""
    for char in password:
        if char in UPPER:
            encrypted_password += UPPER[(UPPER.index(char) + shift) % 26]
        elif char in LOWER:
            encrypted_password += LOWER[(LOWER.index(char) + shift) % 26]
        else:
            encrypted_password += char
    return encrypted_password


def insert_pass():
    """Ask for a password; empty input is not allowed."""
    while True:
        password = input("Insert your password: ").strip()
        if password:
            return password
        print("Error: password cannot be empty.")
