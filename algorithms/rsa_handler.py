from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from core.exceptions import ValidationError, DecryptionError

def load_private_key(pem: bytes, password: str | None = None) -> rsa.RSAPrivateKey:
    try:
        key = serialization.load_pem_private_key(pem, password.encode() if password else None)
        if not isinstance(key, rsa.RSAPrivateKey): raise ValidationError("PEM does not contain an RSA private key.")
        return key
    except (ValueError, TypeError) as exc: raise ValidationError("Invalid RSA private key or password.") from exc

def decrypt(ciphertext: bytes, key: rsa.RSAPrivateKey, scheme: str = "oaep") -> bytes:
    try:
        if scheme == "oaep": pad = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)
        elif scheme == "pkcs1v15": pad = padding.PKCS1v15()
        else: raise ValidationError("Select oaep or pkcs1v15 explicitly.")
        return key.decrypt(ciphertext, pad)
    except ValueError as exc: raise DecryptionError("RSA decryption failed; verify key, padding and ciphertext.") from exc
