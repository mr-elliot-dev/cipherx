# CipherX – Advanced Encrypted Text Decryption Toolkit

CipherX is a modular Python 3.12+ application for encoding detection and explicitly configured decryption. It provides a PySide6 desktop GUI, CLI, file import/export and pytest tests.

## Architecture
- `core/`: dispatcher, heuristic detector, validators, KDF helpers and exceptions.
- `algorithms/`: Base64, Hex, URL, ROT13, Caesar, XOR, Fernet, AES and RSA handlers.
- `gui/`: PySide6 desktop UI, dialogs, widgets and dark theme.
- `utils/`: bounded file reads, safe export and privacy-conscious logging.
- `tests/`: generated-key cryptographic and validation tests.

## Features and limits
Base64, hexadecimal, URL decoding, ROT13, Caesar, repeating-key XOR, Fernet, AES-128/192/256 GCM and CBC (PKCS7), RSA-OAEP and RSA-PKCS1v15 backend support. Detection is heuristic and never proves an algorithm. No keys are guessed. SHA/MD5 hashes are not decryptable. AES-GCM requires the correct key, nonce, tag convention and optional AAD. AES-CBC requires the correct key, IV and padding. OpenSSL `enc` compatibility depends on exact cipher, KDF, digest, salt/header and IV parameters; no universal OpenSSL parser is claimed.

## Install: Kali Linux
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip build-essential
cd cipherx
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Install: Windows 11
Install Python 3.12+ from https://www.python.org/downloads/ and enable PATH.
```powershell
cd cipherx
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run
GUI: `python main.py`
CLI:
```bash
python main.py --cli --detect "SGVsbG8="
python main.py --cli --algorithm base64 --input "SGVsbG8="
python main.py --cli --algorithm rot13 --input "Uryyb"
python main.py --cli --algorithm caesar --shift 3 --input "Khoor"
python main.py --cli --algorithm hex --input "48656c6c6f"
```
AES CLI uses hex ciphertext and hex/Base64 key:
```bash
python main.py --cli --algorithm aes-gcm --input CIPHERTEXT_HEX --key AES_KEY_HEX --nonce NONCE_HEX
python main.py --cli --algorithm aes-cbc --input CIPHERTEXT_HEX --key AES_KEY_HEX --iv IV_HEX
```
Prefix `--input` with `@` to read a UTF-8 text file. `--output` writes to a new file and refuses overwrite. Shell arguments may be visible in process listings/history; avoid passing production secrets on command lines.

## Tests
```bash
pytest -q
pytest --cov=. --cov-report=term-missing
```

## Bangla module guide
- `main.py`: GUI বা CLI চালু করে।
- `config.py`: application version এবং file/input limit রাখে।
- `core/detector.py`: format-এর সম্ভাবনা শনাক্ত করে; নিশ্চিত প্রমাণ দেয় না।
- `core/decrypt_engine.py`: নির্বাচিত algorithm-এর handler চালায়, key অনুমান করে না।
- `core/validators.py`: input ও file size যাচাই করে।
- `core/key_manager.py`: PBKDF2 ও Argon2id KDF এবং AES key parsing করে।
- `core/exceptions.py`: নির্দিষ্ট error class রাখে।
- `algorithms/`: প্রতিটি encoding ও cryptographic operation আলাদা করে।
- `gui/main_window.py`: PySide6 desktop interface।
- `gui/widgets.py`, `dialogs.py`, `styles.py`: reusable UI, message box ও dark theme।
- `utils/file_handler.py`: TXT/JSON/PEM/binary file পড়ে।
- `utils/exporter.py`: নতুন file-এ export করে; overwrite করে না।
- `utils/logger.py`: secret ছাড়া application event log করে।
- `tests/`: বাস্তব cryptographic key দিয়ে automated test।

## Security
Never use data or keys without authorization. No universal decryption exists. Detection cannot establish the cipher. Python immutable objects cannot be guaranteed zeroized from memory. CBC has no authentication; successful padding is not proof of a correct key. RSA is intended for small payloads or hybrid key wrapping, not large files.

## Screenshots
Add captures under `docs/screenshots/` after running the GUI.

## License
MIT. See `LICENSE`.
