from cryptography.fernet import Fernet, InvalidToken
from core.exceptions import AuthenticationError

def decrypt(token: bytes, key: str | bytes) -> bytes:
    try: return Fernet(key.encode() if isinstance(key, str) else key).decrypt(token)
    except (InvalidToken, ValueError, TypeError) as exc:
        raise AuthenticationError("Fernet authentication failed: wrong key or damaged token.") from exc
