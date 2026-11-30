import Qrgen  # file name is Qrgen.py, so the import must match exactly


def user_input():
    """Asks the user if they want to generate a QR code and calls Qrgen."""
    while True:
        user = input("Would you like to make a QR code to a site? Y/N: ").strip().upper()
        if user in ("Y", "N"):
            break
        print("Invalid choice. Please enter Y or N.")

    if user == "N":
        print("Okay, no QR code generated. Goodbye!")
        return

    while True:
        website = input("Enter the website URL: ").strip()
        try:
            output_file = Qrgen.generate_qr_code(website)
            print("Saved scannable PNG image to", output_file)
            return
        except ValueError as error:
            print("Error:", error, "Please try again.")
        except OSError as error:
            print("Error: could not save the image:", error)
            return


def main():
    try:
        user_input()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped by the user.")


if __name__ == "__main__":
    main()
