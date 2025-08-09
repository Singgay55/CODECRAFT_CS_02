"""
image_encrypt.py
Image encryption/decryption using pixel manipulation 
"""

import hashlib
import random
from PIL import Image
import os

def derive_seed(password: str) -> int:
    """Create a numeric seed from the password."""
    h = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return int(h, 16)

def process_image(input_path: str, output_path: str, password: str):
    """Encrypt or decrypt image using XOR on each pixel."""
    seed = derive_seed(password)
    rand = random.Random(seed)

    try:
        img = Image.open(input_path)
    except FileNotFoundError:
        print("❌ File not found. Please check the file name and try again.")
        return

    mode = img.mode
    if mode not in ("RGB", "RGBA", "L"):
        img = img.convert("RGBA")
        mode = img.mode

    pixels = list(img.getdata())
    width, height = img.size
    new_pixels = []

    if mode == "L":
        for px in pixels:
            k = rand.getrandbits(8)
            new_pixels.append(px ^ k)
        out = Image.new("L", (width, height))
    else:
        for px in pixels:
            new_chan = [(c ^ rand.getrandbits(8)) for c in px]
            new_pixels.append(tuple(new_chan))
        out = Image.new(mode, (width, height))

    out.putdata(new_pixels)
    out.save(output_path)
    print(f"✅ Success! Saved output as: {output_path}")

def main():
    print("\n=== Pixel Manipulation Image Encryption Tool ===")
    print("1. Encrypt an image")
    print("2. Decrypt an image")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ").strip()

    if choice not in ("1", "2"):
        if choice == "3":
            print("Exiting...")
        else:
            print("❌ Invalid choice.")
        return

    input_file = input("Enter input image filename (with extension): ").strip()
    password = input("Enter password: ").strip()

    # Auto-generate output file name
    name, ext = os.path.splitext(input_file)
    output_file = f"{name}_{'enc' if choice == '1' else 'dec'}{ext}"

    process_image(input_file, output_file, password)

if __name__ == "__main__":
    main()
