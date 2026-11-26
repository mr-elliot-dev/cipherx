# ⚡ CipherX
### Advanced Encrypted Text Decryption Toolkit

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12+-blue?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-green?style=for-the-badge">
  <img src="https://img.shields.io/badge/Cryptography-AES%20%7C%20RSA%20%7C%20Fernet-red?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge">
</p>

<p align="center">
  <b>Analyze. Identify. Decode. Decrypt.</b>
  <br>
  A Python-based toolkit for encrypted text analysis and authorized decryption.
</p>

---

## 🖥️ Overview

**CipherX** is an advanced Python application designed to identify common encoding formats and decrypt supported encrypted data when the correct cryptographic key and parameters are available.

Built with Python, Cryptography and PySide6, CipherX provides both a modern desktop interface and a command-line interface.

> ⚠️ CipherX does not crack encryption, guess secret keys, or provide universal decryption. Correct keys and parameters are required.

## ✨ Features

- Multi-format encoding detection
- Base64, Hexadecimal and URL decoding
- ROT13 and Caesar cipher
- XOR cipher
- Fernet authenticated decryption
- AES-128 / AES-192 / AES-256
- AES-GCM and AES-CBC
- RSA private-key decryption
- RSA-OAEP and PKCS1v15 backend support
- PBKDF2 and Argon2id key derivation utilities
- Modern dark-themed PySide6 GUI
- Command-line interface
- TXT, JSON and PEM input support
- Plaintext and JSON report export
- Input validation and error handling

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core programming |
| Cryptography | Encryption/decryption |
| PySide6 | Desktop GUI |
| Argon2-cffi | Password-based KDF |
| Pyperclip | Clipboard dependency |
| Pydantic | Data validation dependency |
| Pytest | Automated testing |

## 📂 Project Structure

```text
CipherX/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── algorithms/
│   ├── base64_handler.py
│   ├── hex_handler.py
│   ├── url_handler.py
│   ├── caesar.py
│   ├── xor_cipher.py
│   ├── fernet_handler.py
│   ├── aes_handler.py
│   └── rsa_handler.py
│
├── core/
│   ├── detector.py
│   ├── decrypt_engine.py
│   ├── validators.py
│   ├── key_manager.py
│   └── exceptions.py
│
├── gui/
│   ├── main_window.py
│   ├── widgets.py
│   ├── dialogs.py
│   └── styles.py
│
├── utils/
│   ├── file_handler.py
│   ├── logger.py
│   └── exporter.py
│
├── samples/
│
└── tests/
    ├── test_aes.py
    ├── test_fernet.py
    ├── test_rsa.py
    ├── test_encoding.py
    └── test_validation.py
```

## 🚀 Installation

### Kali Linux / Ubuntu

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip unzip -y

git clone https://github.com/mr-elliot-dev/cipherx

cd CipherX

python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

### Windows 11

```powershell
git clone https://github.com/mr-elliot-dev/CipherX.git

cd CipherX

py -3.12 -m venv venv

venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## ⚙️ Usage

### Launch GUI

```bash
python main.py
```

### Command Line Interface

**Base64 decoding**

```bash
python main.py --cli --algorithm base64 --input "SGVsbG8="
```

**Hexadecimal decoding**

```bash
python main.py --cli --algorithm hex --input "48656c6c6f"
```

**ROT13 decoding**

```bash
python main.py --cli --algorithm rot13 --input "Uryyb"
```

**Caesar cipher**

```bash
python main.py --cli --algorithm caesar --shift 3 --input "Khoor"
```

**Format detection**

```bash
python main.py --cli --detect "SGVsbG8="
```

## 🔐 Supported Cryptographic Operations

| Algorithm | Operation |
|---|---|
| Base64 | Decode |
| Hex | Decode |
| URL | Decode |
| ROT13 | Decode |
| Caesar | Decode |
| XOR | Decrypt |
| Fernet | Decrypt |
| AES-GCM | Authenticated decrypt |
| AES-CBC | PKCS7 padded decrypt |
| RSA-OAEP | Private-key decrypt |
| RSA-PKCS1v15 | Backend support |

## 🧪 Testing

Run automated tests:

```bash
pytest -v
```

Run coverage:

```bash
pytest --cov=. --cov-report=term-missing
```

Tests use generated cryptographic keys and actual encrypted sample data.

## ⚠️ Security Notes

- Encoding is not encryption.
- SHA-256 and MD5 hashes cannot be decrypted.
- AES requires the correct key, IV or nonce and applicable authentication tag.
- RSA requires the corresponding private key.
- Fernet requires the correct secret key.
- Detection confidence is heuristic, not proof.
- Never share private keys or passwords.
- Do not use the toolkit on data without authorization.

## 📸 Screenshots

Add screenshots of the application here:

```text
docs/
└── screenshots/
    ├── main-interface.png
    ├── detection.png
    └── decryption.png
```

## 🎯 Project Purpose

CipherX is developed as an educational and practical cryptography toolkit for learning about encoding formats, cryptographic algorithms, key management and secure data handling.

## 👨‍💻 Author

**mr-elliot-dev**

GitHub: https://github.com/mr-elliot-dev

## 📜 License

This project is licensed under the MIT License.

See [LICENSE](LICENSE) for details.

---

<p align="center">
  <b>⚡ CipherX — Understand the Cipher. Control the Key.</b>
</p>
