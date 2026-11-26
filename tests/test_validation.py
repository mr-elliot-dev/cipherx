import pytest
from core.validators import validate_text
from core.exceptions import ValidationError
from core.detector import detect
from core.key_manager import KeyManager

def test_empty_and_large():
    with pytest.raises(ValidationError): validate_text("")
    with pytest.raises(ValidationError): validate_text("x"*(5*1024*1024+1))
def test_hash_detection():
    d=detect("a"*64)[0]
    assert "hash" in d.format.lower() and "not decryptable" in d.limitations.lower()
def test_kdf():
    salt=KeyManager.generate_salt()
    assert len(KeyManager.pbkdf2("pass",salt))==32
    assert len(KeyManager.argon2id("pass",salt))==32
