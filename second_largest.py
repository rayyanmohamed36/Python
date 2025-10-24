def second_largest(a: int, b: int, c: int) -> int:
    """Return the second largest of three numbers."""
    nums = [a, b, c]
    nums.sort()
    return nums[1]


if __name__ == "__main__":
    print(second_largest(120, 11, 400))
    print(second_largest(10213, 312, 10))
    print(second_largest(10, 3, 450))
