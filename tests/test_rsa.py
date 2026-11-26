import pytest
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from algorithms.rsa_handler import load_private_key,decrypt
from core.exceptions import ValidationError,DecryptionError

def test_rsa_oaep():
    k=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    c=k.public_key().encrypt(b"rsa plaintext",padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
    pem=k.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption())
    assert decrypt(c,load_private_key(pem))==b"rsa plaintext"
def test_invalid_pem():
    with pytest.raises(ValidationError): load_private_key(b"not pem")
def test_wrong_rsa_key():
    k=rsa.generate_private_key(public_exponent=65537,key_size=2048); other=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    c=k.public_key().encrypt(b"x",padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
    with pytest.raises(DecryptionError): decrypt(c,other)
