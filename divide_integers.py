def divide(dividend: int, divisor: int):
    if divisor == 0:
        return "division by zero is not possible"
    if dividend < 0 or divisor < 0:
        raise ValueError("Only positive integers are supported")
    count = 0
    while dividend >= divisor:
        dividend -= divisor
        count += 1
    return count


if __name__ == "__main__":
    print(divide(10, 3)) 
    print(divide(7, 0)) 
