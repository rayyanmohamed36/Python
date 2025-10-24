import re


def validate_password(pw: str) -> bool:
    if not isinstance(pw, str):
        return False
    if not 8 <= len(pw) <= 32:
        return False
    if not re.match(r"^[A-Za-z]", pw):
        return False
    if re.search(r'[\/"\'"\s]', pw):
        return False
    if not re.fullmatch(r"[A-Za-z0-9!@#\$%\^&_*\.=]+", pw):
        return False
    return True


if __name__ == "__main__":
    samples = ["Password@123", "Pass word123"]
    for s in samples:
        print(s, "->", "Valid" if validate_password(s) else "Invalid")
