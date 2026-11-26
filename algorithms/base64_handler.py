import base64
from core.exceptions import ValidationError

def decode(data: str) -> bytes:
    try: return base64.b64decode("".join(data.split()), validate=True)
    except Exception as exc: raise ValidationError("Invalid Base64 input.") from exc
