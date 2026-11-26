import os, pytest
from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
from cryptography.hazmat.primitives import padding
from algorithms.aes_handler import decrypt_gcm,decrypt_cbc
from core.exceptions import AuthenticationError,ValidationError,DecryptionError

def test_gcm_roundtrip():
    k,n,p=os.urandom(32),os.urandom(12),"বাংলা café".encode()
    e=Cipher(algorithms.AES(k),modes.GCM(n)).encryptor(); c=e.update(p)+e.finalize()
    assert decrypt_gcm(c,k,n,e.tag)==p
def test_gcm_auth_fail():
    with pytest.raises(AuthenticationError): decrypt_gcm(b"cipher",os.urandom(32),os.urandom(12),os.urandom(16))
def test_cbc_roundtrip():
    k,iv,p=os.urandom(16),os.urandom(16),b"hello"
    pad=padding.PKCS7(128).padder(); pp=pad.update(p)+pad.finalize()
    e=Cipher(algorithms.AES(k),modes.CBC(iv)).encryptor(); c=e.update(pp)+e.finalize()
    assert decrypt_cbc(c,k,iv)==p
def test_bad_iv_and_wrong_padding():
    with pytest.raises(ValidationError): decrypt_cbc(b"x"*16,os.urandom(16),b"bad")
    with pytest.raises((DecryptionError,ValidationError)): decrypt_cbc(b"x"*16,os.urandom(16),os.urandom(16))
