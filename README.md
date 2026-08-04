# QR Code Generator

A simple Python script that turns any text or URL into a scannable QR code image, using the [`qrcode`](https://pypi.org/project/qrcode/) library.

## Features

- Encode any text or URL into a QR code
- Auto-sizes the QR grid to fit your data
- Configurable colors, box size, and border
- Saves output as a PNG image

## Requirements

- Python 3.8+
- [`qrcode`](https://pypi.org/project/qrcode/) with the Pillow (PIL) extra

## Installation

Clone this repository, then install the dependency:

```bash
pip install qrcode[pil]
```

> **Note:** If you have multiple Python installations, make sure you install into the same one you'll run the script with:
> ```bash
> python -m pip install qrcode[pil]
> ```

## Usage

### Run interactively

```bash
python qr_generator.py
```

You'll be prompted to enter text or a URL. The QR code is saved as `qrcode.png` in the same folder.

```
Enter text or URL to encode: https://github.com/your-username
QR code saved to: qrcode.png
```

### Use as a function in your own code

```python
from qr_generator import generate_qr

generate_qr("https://example.com", "example_qr.png")
```

## Function reference

```python
generate_qr(data, filename="qrcode.png", fill_color="black",
            back_color="white", box_size=10, border=4)
```

| Parameter | Description | Default |
|---|---|---|
| `data` | Text or URL to encode | — |
| `filename` | Output image file path | `"qrcode.png"` |
| `fill_color` | Color of the QR code squares | `"black"` |
| `back_color` | Background color | `"white"` |
| `box_size` | Pixel size of each grid module | `10` |
| `border` | Border thickness (in modules) | `4` |

## How it works

1. **Input** — you provide text or a URL.
2. **`qrcode.QRCode()`** — configures the grid version, error-correction level, box size, and border.
3. **`add_data()` + `make(fit=True)`** — encodes your data into a QR matrix, growing the grid automatically to fit.
4. **`make_image()`** — renders the matrix into a Pillow image.
5. **`img.save()`** — writes the final PNG to disk.

## Scanning

Most phones can scan a QR code directly from the built-in **Camera app** — no separate scanner app needed. Point the camera at the code, hold steady for a second, and tap the notification/link that appears.

## Notes on privacy

Don't encode private links (like a WhatsApp group invite or personal data) into a QR code image you plan to commit or share publicly — anyone who finds the image can scan it, and once it's in your git history, it can remain accessible even after deletion.

## License

Feel free to use, modify, and share this project.