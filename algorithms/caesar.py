import codecs

def rot13(data: str) -> str:
    return codecs.decode(data, "rot_13")

def caesar(data: str, shift: int) -> str:
    shift %= 26
    out = []
    for c in data:
        if "a" <= c <= "z": out.append(chr((ord(c)-97-shift)%26+97))
        elif "A" <= c <= "Z": out.append(chr((ord(c)-65-shift)%26+65))
        else: out.append(c)
    return "".join(out)
