from collections import Counter


def is_anagram(word1: str, word2: str) -> bool:
    """Return True if word1 and word2 are anagrams.

    Comparison is case-insensitive and ignores spaces. Does not use sorted()
    directly on the raw strings; uses Counter to compare character counts.
    """
    if word1 is None or word2 is None:
        return False
    a = word1.replace(" ", "").lower()
    b = word2.replace(" ", "").lower()
    return Counter(a) == Counter(b)


if __name__ == "__main__":
    print(is_anagram("listen", "silent"))  # True
    print(is_anagram("hello", "world"))    # False
