def is_good(n: int) -> bool:
    return n > 0 and n % 4 == 0


if __name__ == "__main__":
    for val in [8, 17, 52, 3]:
        print(val, "Good" if is_good(val) else "Not Good")
