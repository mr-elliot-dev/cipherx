from core.exceptions import ValidationError

def decode(data: str) -> bytes:
    try:
        value = "".join(data.split())
        if len(value) % 2: raise ValueError()
        return bytes.fromhex(value)
    except ValueError as exc: raise ValidationError("Invalid hexadecimal input.") from exc
