def is_good(n: int) -> bool:
    """Return True if n bits equal exactly X nibbles (nibbles are 4 bits).

    A program is "Good" if n > 0 and n is divisible by 4.
    """
    return n > 0 and n % 4 == 0


if __name__ == "__main__":
    for val in [8, 17, 52, 3]:
        print(val, "Good" if is_good(val) else "Not Good")
