import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H
)
from PIL import ImageColor
import os
def generate_qr():
    print("\n===== CUSTOM QR CODE GENERATOR =====")
    data = input("Enter text, URL, or contact details: ").strip()
    if not data:
        print("Error: Input cannot be empty!")
        return
    print("\nError Correction Levels:")
    print("L - Low")
    print("M - Medium")
    print("Q - Quartile")
    print("H - High")
    level = input("Choose error correction level (L/M/Q/H): ").upper()
    correction_levels = {
        "L": ERROR_CORRECT_L,
        "M": ERROR_CORRECT_M,
        "Q": ERROR_CORRECT_Q,
        "H": ERROR_CORRECT_H
    }
    if level not in correction_levels:
        print("Invalid error correction level!")
        return
    version_input = input("Enter QR version (1-40) or press Enter for Auto: ")
    if version_input.strip() == "":
        version = None
    else:
        try:
            version = int(version_input)
            if not 1 <= version <= 40:
                print("Version must be between 1 and 40!")
                return
        except ValueError:
            print("Enter a valid number!")
            return
    try:
        box_size = int(input("Enter box size (recommended 10): "))
        if box_size < 1:
            print("Box size must be positive!")
            return
        border = int(input("Enter border size (recommended 4): "))
        if border < 0:
            print("Border cannot be negative!")
            return
    except ValueError:
        print("Enter valid numbers!")
        return
    fill_color = input("Enter QR foreground color (e.g. black): ").strip()
    back_color = input("Enter background color (e.g. white): ").strip()
    try:
        ImageColor.getrgb(fill_color)
        ImageColor.getrgb(back_color)
    except ValueError:
        print("Invalid color entered!")
        return
    filename = input("Enter output filename (without extension): ").strip()
    if not filename:
        filename = "my_qr_code"
    filename = os.path.basename(filename)
    filename = os.path.splitext(filename)[0]
    qr = qrcode.QRCode(
        version=version,
        error_correction=correction_levels[level],
        box_size=box_size,
        border=border
    )

    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color=fill_color,
        back_color=back_color
    ).convert("RGB")
    output_folder = "output"
    os.makedirs(output_folder, exist_ok=True)
    output_path = os.path.join(output_folder, filename + ".png")
    counter = 1
    while os.path.exists(output_path):
        output_path = os.path.join(
            output_folder,
            f"{filename}_{counter}.png"
        )
        counter += 1
    image.save(output_path)
    print("\nQR CODE GENERATED SUCCESSFULLY!")
    print("Saved at:", output_path)
    print("Final QR version:", qr.version)
    print("Image resolution:", image.size)
if __name__ == "__main__":
    try:
        generate_qr()
    except KeyboardInterrupt:
        print("\nProgram cancelled.")
    except Exception as error:
        print("An unexpected error occurred:", error)