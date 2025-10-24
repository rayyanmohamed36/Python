def mapping(lst: list) -> dict:
    return {c: c.upper() for c in lst}


if __name__ == "__main__":
    print(mapping(["p", "s"]))
