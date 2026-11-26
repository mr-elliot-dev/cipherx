from algorithms import base64_handler, hex_handler, url_handler, caesar, xor_cipher, fernet_handler, aes_handler, rsa_handler
from core.validators import validate_text
from core.exceptions import UnsupportedFormatError

class DecryptEngine:
    @staticmethod
    def run(algorithm: str, data: str, **p) -> str:
        validate_text(data)
        if algorithm == "base64": raw=base64_handler.decode(data)
        elif algorithm == "hex": raw=hex_handler.decode(data)
        elif algorithm == "url": raw=url_handler.decode(data)
        elif algorithm == "rot13": return caesar.rot13(data)
        elif algorithm == "caesar": return caesar.caesar(data,int(p["shift"]))
        elif algorithm == "xor": raw=xor_cipher.decrypt(data.encode(),p["key"].encode())
        elif algorithm == "fernet": raw=fernet_handler.decrypt(data.encode("ascii"),p["key"])
        elif algorithm == "aes-gcm": raw=aes_handler.decrypt_gcm(bytes.fromhex(data),p["key"],p["nonce"],p.get("tag"),p.get("aad"))
        elif algorithm == "aes-cbc": raw=aes_handler.decrypt_cbc(bytes.fromhex(data),p["key"],p["iv"])
        elif algorithm == "rsa":
            key=rsa_handler.load_private_key(p["private_key_pem"],p.get("password"))
            raw=rsa_handler.decrypt(bytes.fromhex(data),key,p.get("scheme","oaep"))
        else: raise UnsupportedFormatError("Unsupported algorithm: "+algorithm)
        try: return raw.decode(p.get("encoding","utf-8"))
        except UnicodeDecodeError as exc: raise UnsupportedFormatError("Output is binary or not valid UTF-8 text.") from exc
