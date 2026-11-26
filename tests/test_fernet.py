import pytest
from cryptography.fernet import Fernet
from algorithms.fernet_handler import decrypt
from core.exceptions import AuthenticationError

def test_fernet_unicode():
    k=Fernet.generate_key(); t=Fernet(k).encrypt("বাংলা café".encode())
    assert decrypt(t,k).decode()=="বাংলা café"
def test_wrong_key():
    k=Fernet.generate_key(); t=Fernet(k).encrypt(b"secret")
    with pytest.raises(AuthenticationError): decrypt(t,Fernet.generate_key())
