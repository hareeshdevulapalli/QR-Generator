#!/usr/bin/env python3
"""
Biox Systems — QR Code Generator (Assignment 2)

Prompts for a web address and saves a PNG quick-response image.
Denso Wave introduced QR codes in 1994 as a 2D machine-readable format.

Run: python biox_qr_generator.py
"""

import sys  # Stops the program when the user types a quit command
from pathlib import Path  # Locates the script folder for saving the PNG
from urllib.parse import urlparse  # Breaks a link into scheme, host, and path

import qrcode  # External package that draws QR matrices

# Filename used when the operator accepts the default at the save prompt
BIOX_DEFAULT_PNG = "biox_systems_qr.png"

# Keyboard tokens that close the session without creating an image
QUIT_COMMANDS = ("quit", "exit", "q")


def format_web_address(entered_link: str) -> str:
    """
    Turn raw keyboard text into a link scanners can open.

    Operators often skip the protocol. We prepend https:// when the
    parsed scheme field is blank.
    """
    entered_link = entered_link.strip()

    address_parts = urlparse(entered_link)
    if entered_link and not address_parts.scheme:
        return f"https://{entered_link}"

    return entered_link


def link_passes_check(entered_link: str) -> bool:
    """
    Decide whether entered_link contains a usable host name.

    netloc holds the domain portion after normalization (e.g. degrees.ucumberlands.edu).
    """
    address_parts = urlparse(format_web_address(entered_link))
    return bool(address_parts.netloc)


def create_scannable_png(entered_link: str, png_destination: Path) -> None:
    """
    Encode entered_link inside a QR matrix and persist it as a PNG.

    box_size sets pixels per module; border is the required quiet margin.
    """
    link_for_encoding = format_web_address(entered_link)

    matrix_factory = qrcode.QRCode(box_size=10, border=4)
    matrix_factory.add_data(link_for_encoding)
    matrix_factory.make(fit=True)

    png_bitmap = matrix_factory.make_image(fill_color="black", back_color="white")
    png_bitmap.save(png_destination)


def start_biox_session() -> None:
    """Drive the console workflow for Biox Systems QR creation."""
    print("=" * 50)
    print("  Biox Systems — QR Code Generator")
    print("=" * 50)

    while True:
        entered_link = input("\nWeb address to encode (or 'quit'): ").strip()

        if entered_link.lower() in QUIT_COMMANDS:
            sys.exit(0)

        if link_passes_check(entered_link):
            break

        print("That link looks wrong. Example: https://degrees.ucumberlands.edu/")

    chosen_name = (
        input(f"PNG filename [{BIOX_DEFAULT_PNG}]: ").strip() or BIOX_DEFAULT_PNG
    )
    script_folder = Path(__file__).resolve().parent
    png_destination = script_folder / chosen_name

    try:
        create_scannable_png(entered_link, png_destination)
    except OSError as save_error:
        print(f"PNG write failed: {save_error}", file=sys.stderr)
        sys.exit(1)

    final_link = format_web_address(entered_link)
    print(f"\nEmbedded link: {final_link}")
    print(f"Image location: {png_destination}")


if __name__ == "__main__":
    start_biox_session()
