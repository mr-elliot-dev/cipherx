import os
from argon2.low_level import hash_secret_raw, Type
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from core.exceptions import ValidationError

class KeyManager:
    @staticmethod
    def generate_salt(length: int = 16) -> bytes:
        if not 16 <= length <= 64: raise ValidationError("Salt length must be 16-64 bytes.")
        return os.urandom(length)

    @staticmethod
    def pbkdf2(password: str, salt: bytes, length: int = 32, iterations: int = 600000) -> bytes:
        if not password or len(salt) < 16 or length not in (16, 24, 32) or not 100000 <= iterations <= 2000000:
            raise ValidationError("Invalid PBKDF2 parameters.")
        return PBKDF2HMAC(hashes.SHA256(), length, salt, iterations).derive(password.encode())

    @staticmethod
    def argon2id(password: str, salt: bytes, length: int = 32) -> bytes:
        if not password or len(salt) < 16 or length not in (16, 24, 32):
            raise ValidationError("Invalid Argon2id parameters.")
        return hash_secret_raw(password.encode(), salt, 3, 65536, 2, length, Type.ID)

    @staticmethod
    def parse_key(value: str) -> bytes:
        try:
            raw = bytes.fromhex(value.strip())
        except ValueError:
            import base64
            try: raw = base64.b64decode(value, validate=True)
            except Exception as exc: raise ValidationError("Key must be hex or Base64.") from exc
        if len(raw) not in (16, 24, 32): raise ValidationError("AES key must be 16, 24, or 32 bytes.")
        return raw
