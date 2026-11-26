import pytest
from algorithms.base64_handler import decode as b64
from algorithms.hex_handler import decode as hx
from algorithms.url_handler import decode as url
from algorithms.caesar import rot13,caesar
from core.exceptions import ValidationError

def test_base64(): assert b64("SGVsbG8=")==b"Hello"
def test_invalid_base64():
    with pytest.raises(ValidationError): b64("bad%%")
def test_hex():
    assert hx("4869")==b"Hi"
    with pytest.raises(ValidationError): hx("abc")
def test_url_unicode(): assert url("caf%C3%A9").decode()=="café"
def test_caesar_rot13(): assert rot13("Uryyb")=="Hello" and caesar("Khoor",3)=="Hello"
