# QR Kod Üretici

A small Tkinter desktop utility that creates real QR code images from text or URLs.

## Features

- Generate QR codes as PNG files.
- Save output to a location selected through the native file dialog.
- Support text and URLs up to 2,048 characters.
- Use the maintained `qrcode` Python package with Pillow image support.
- No network request is made when generating the QR image.

## Requirements

- Python 3.10+
- Tkinter
- Dependencies from `requirements.txt`

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python qr_kod_uret.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
