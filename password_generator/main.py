import passgen


def main():
    try:
        password = passgen.insert_pass()
        strength = passgen.password_strength(password)
        while not passgen.check_password(strength):
            password = passgen.password_generator()
            strength = passgen.password_strength(password)
        final = passgen.caesar_cipher(password)
        print("Your final password is:", final)
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped by the user.")


if __name__ == "__main__":
    main()
