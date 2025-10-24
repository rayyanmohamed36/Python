def mapping(lst: list) -> dict:
    """Return dictionary mapping each lowercase letter to its uppercase.

    Example: mapping(['p','s']) -> {'p': 'P', 's': 'S'}
    """
    return {c: c.upper() for c in lst}


if __name__ == "__main__":
    print(mapping(["p", "s"]))
