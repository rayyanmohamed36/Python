"""Run quick demonstrations for each implemented function."""
from is_anagram import is_anagram
from factorial import factorial
from count_sheep import count_sheep
from interacting_strings import interact
from mapping_dict import mapping
from password_validation import validate_password
from good_program import is_good
from second_largest import second_largest
from divide_integers import divide
from longest_word import longest_word_length


def run():
    print("is_anagram examples:")
    print(is_anagram("listen", "silent"))
    print(is_anagram("hello", "world"))
    print()

    print("factorial(5):", factorial(5))
    print()

    print("count_sheep(3, 'sheep'):")
    print(count_sheep(3, "sheep"))
    print()

    print("interacting_strings examples:")
    print(interact("--++--", "++--++"))
    print(interact("-+-+-+", "-+-+-+"))
    print(interact("-++-", "-+-+"))
    print()

    print("mapping examples:")
    print(mapping(["p", "s"]))
    print(mapping(["a", "b", "c"]))
    print()

    print("password validation examples:")
    print("Password@123 ->", "Valid" if validate_password("Password@123") else "Invalid")
    print("Pass word123 ->", "Valid" if validate_password("Pass word123") else "Invalid")
    print()

    print("good_program examples:")
    for x in [8, 17, 52, 3]:
        print(x, "->", "Good" if is_good(x) else "Not Good")
    print()

    print("second_largest examples:")
    print(second_largest(120, 11, 400))
    print(second_largest(10213, 312, 10))
    print(second_largest(10, 3, 450))
    print()

    print("divide_integers examples:")
    print(divide(10, 3))
    print(divide(7, 0))
    print()

    print("longest_word example:")
    print(longest_word_length("The quick brown fox jumps over the lazy dog"))


if __name__ == "__main__":
    run()
