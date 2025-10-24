def factorial(n: int) -> int:
    """Return factorial of n using recursion.

    Raises ValueError for negative inputs.
    """
    if n < 0:
        raise ValueError("factorial() not defined for negative values")
    if n == 0:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    print(factorial(5))  # 120
