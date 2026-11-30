import sys

try:
    import qrcode
except ImportError:
    print("Error: the 'qrcode' library is not installed.")
    print("Install it with: pip install qrcode[pil]")
    sys.exit(1)

from urllib.parse import urlparse


def is_valid_url(url: str) -> bool:
    """Return True if the URL has http/https, a domain with a dot and no spaces."""
    if " " in url:
        return False
    parts = urlparse(url)
    return parts.scheme in ("http", "https") and "." in parts.netloc


def generate_qr_code(
    url: str,
    filename: str = "website_qr.png",
    fill_color: str = "black",
    back_color: str = "white",
) -> str:
    """Create a QR code for the URL and save it as a PNG. Raises ValueError for a bad URL."""
    url = url.strip()
    if not url:
        raise ValueError("URL cannot be empty.")

    # Automatically prepend https:// if the user omitted the protocol
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"

    if not is_valid_url(url):
        raise ValueError(f"'{url}' is not a valid website address.")

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(filename)  # may raise OSError (bad folder, no permission)
    return filename


if __name__ == "__main__":
    try:
        print("Saved:", generate_qr_code(input("Enter the website URL: ")))
    except ValueError as error:
        print("Error:", error)
    except OSError as error:
        print("Error: could not save the image:", error)
