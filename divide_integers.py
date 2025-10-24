def divide(dividend: int, divisor: int):
    """Divide two positive integers using repeated subtraction.

    Returns integer quotient. If divisor == 0, returns the error message
    string required by the spec.
    """
    if divisor == 0:
        return "division by zero is not possible"
    if dividend < 0 or divisor < 0:
        # Problem statement assumes positive integers; handle negatives as error
        raise ValueError("Only positive integers are supported")
    count = 0
    while dividend >= divisor:
        dividend -= divisor
        count += 1
    return count


if __name__ == "__main__":
    print(divide(10, 3))  # 3
    print(divide(7, 0))   # division by zero is not possible
