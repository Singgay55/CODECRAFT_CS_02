# CODECRAFT_CS_02 – Pixel Manipulation for Image Encryption

## 📌 Task
**Task 02** from the Code Craft Cyber Security Internship.  
Develop a simple image encryption tool using pixel manipulation. The program can encrypt and decrypt images using a password, by altering pixel values in a reversible way.

---

## 🛠️ How It Works
- Uses a password to generate a **deterministic pseudo-random key stream** via SHA-256.
- Performs XOR on each pixel channel with the generated key stream.
- Running the tool again with the **same password** reverses the process (decrypts).
- Works with most image formats: `.png`, `.jpg`, `.bmp`, etc.

---

## 📋 Requirements
- Python 3.8 or higher
- Pillow library

### Install Pillow:
```bash
pip install pillow
