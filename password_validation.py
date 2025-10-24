import re


def validate_password(pw: str) -> bool:
    """Validate password per given rules.

    Rules applied (assumptions explained):
      - Length between 8 and 32 inclusive.
      - Must start with an alphabetic letter (A-Z or a-z).
      - Allowed characters: letters, digits, and ! @ # $ % ^ & _ * = .
      - Disallowed characters: / \ " ' and spaces.

    Note: The prompt lists '=' in both allowed and disallowed lists; we assume
    '=' is allowed and the disallowed list was intended to be the other characters.
    """
    if not isinstance(pw, str):
        return False
    if not 8 <= len(pw) <= 32:
        return False
    if not re.match(r"^[A-Za-z]", pw):
        return False
    # Disallowed characters quick check
    if re.search(r'[\/"\'"\s]', pw):
        return False
    # Check allowed character set only
    if not re.fullmatch(r"[A-Za-z0-9!@#\$%\^&_*\.=]+", pw):
        return False
    return True


if __name__ == "__main__":
    samples = ["Password@123", "Pass word123"]
    for s in samples:
        print(s, "->", "Valid" if validate_password(s) else "Invalid")
