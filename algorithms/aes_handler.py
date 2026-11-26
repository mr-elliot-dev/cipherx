from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.exceptions import InvalidTag
from core.exceptions import AuthenticationError, DecryptionError, ValidationError

def decrypt_gcm(ciphertext: bytes, key: bytes, nonce: bytes, tag: bytes | None = None, aad: bytes | None = None) -> bytes:
    if len(key) not in (16,24,32): raise ValidationError("AES key must be 16/24/32 bytes.")
    if len(nonce) not in (12,16): raise ValidationError("Invalid GCM nonce length.")
    try:
        if tag is None:
            if len(ciphertext) < 16: raise ValidationError("GCM data must include a 16-byte tag.")
            ciphertext, tag = ciphertext[:-16], ciphertext[-16:]
        dec = Cipher(algorithms.AES(key), modes.GCM(nonce, tag)).decryptor()
        if aad: dec.authenticate_additional_data(aad)
        return dec.update(ciphertext) + dec.finalize()
    except InvalidTag as exc: raise AuthenticationError("AES-GCM authentication failed.") from exc

def decrypt_cbc(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    if len(key) not in (16,24,32): raise ValidationError("AES key must be 16/24/32 bytes.")
    if len(iv) != 16: raise ValidationError("AES-CBC IV must be 16 bytes.")
    if not ciphertext or len(ciphertext) % 16: raise ValidationError("CBC ciphertext must be non-empty and block aligned.")
    try:
        dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
        padded = dec.update(ciphertext) + dec.finalize()
        unpad = padding.PKCS7(128).unpadder()
        return unpad.update(padded) + unpad.finalize()
    except ValueError as exc: raise DecryptionError("CBC failed; check key, IV, ciphertext and PKCS7 padding.") from exc
