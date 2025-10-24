def count_sheep(n: int, word: str) -> str:
    if n <= 0:
        return ""
    return "\n".join(f"{i} {word}" for i in range(1, n + 1))


if __name__ == "__main__":
    print(count_sheep(3, "sheep"))
