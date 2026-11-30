QR Code Generator
Description
This project is a simple Python program that generates QR codes for websites. The user can enter a website URL, and the program creates a scannable QR code and saves it as a PNG image.

Features
- Generate QR codes for website URLs.
- Automatically adds `https://` if the user does not enter a protocol.
- Checks if the URL input is empty.
- Saves the generated QR code as a PNG image.
- Uses black QR code squares with a white background.

Requirements
- Python 3
- qrcode
- Pillow

Installation
Install the required libraries using pip:

bash
pip install qrcode[pil]

## How to Run
1. Make sure both `ui.py` and `Qrgen.py` are in the same folder.
2. Run the main program:
python ui.py

3. Enter `Y` to generate a QR code.
4. Enter the website URL.
5. The QR code will be saved as `website_qr.png` in the project folder.


## Example
Input:
Would you like to make a QR code to a site? Y/N: Y
Enter the website URL: (example) google.com


Output:
Saved scannable PNG image to website_qr.png


