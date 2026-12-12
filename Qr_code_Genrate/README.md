# 📱 Custom QR Code Generator (Python)

A lightweight Python command-line utility that converts any URL or text into a high-contrast QR code image and saves it directly to your local storage.

---

## ✨ Features
- **Custom URL Encoding:** Takes any URL or string input and encodes it into a scannable QR code.
- **Custom Output Path:** Lets you specify the exact filename and location (e.g., `my_qr.png`).
- **Clean Formatting:** Uses `box_size=10` and `border=4` with crisp black-and-white contrast for easy scanning.

---
### 📸 Sample Output QR Code
![Sample QR Code](Linked.in.jpg)

## 📋 Prerequisites

This script requires the `qrcode` library along with `Pillow` (for saving image files). Install them using pip:

```bash
pip install qrcode[pil]
