import qrcode

def generate_qr(data, filename="qrcode.png", box_size=10, border=4):
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    return filename

if __name__ == "__main__":
    text = input("Enter text or URL to encode: ").strip()
    if not text:
        text = "https://example.com"
        print(f"No input given, using default: {text}")
    saved_path = generate_qr(text, "qrcode.png")
    print(f"QR code saved to: {saved_path}")