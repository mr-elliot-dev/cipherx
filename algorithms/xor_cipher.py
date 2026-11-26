from core.exceptions import ValidationError

def decrypt(data: bytes, key: bytes) -> bytes:
    if not key: raise ValidationError("XOR key cannot be empty.")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))
