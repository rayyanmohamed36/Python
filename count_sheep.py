def count_sheep(n: int, word: str) -> str:
    """Return a string that counts from 1 to n, each line as '<i> <word>'.

    Example: count_sheep(3, 'sheep') -> '1 sheep\n2 sheep\n3 sheep'
    """
    if n <= 0:
        return ""
    return "\n".join(f"{i} {word}" for i in range(1, n + 1))


if __name__ == "__main__":
    print(count_sheep(3, "sheep"))
