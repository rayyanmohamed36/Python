from itertools import zip_longest


def interact(s1: str, s2: str) -> str:
    """Return interaction string between s1 and s2 composed of '+' and '-'.

    Rules:
      + and + => +
      - and - => -
      + and - (or - and +) => 0

    If strings have different lengths, treat missing positions as neutral,
    which results in '0' at that position.
    """
    out = []
    for a, b in zip_longest(s1, s2, fillvalue="0"):
        if a == "0" or b == "0":
            out.append("0")
        elif a == "+" and b == "+":
            out.append("+")
        elif a == "-" and b == "-":
            out.append("-")
        else:
            out.append("0")
    return "".join(out)


if __name__ == "__main__":
    print(interact("--++--", "++--++"))  # 000000
    print(interact("-+-+-+", "-+-+-+"))  # -+-+-+
    print(interact("-++-", "-+-+"))      # -+00
