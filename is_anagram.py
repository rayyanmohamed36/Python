from collections import Counter


def is_anagram(word1: str, word2: str) -> bool:
    if word1 is None or word2 is None:
        return False
    a = word1.replace(" ", "").lower()
    b = word2.replace(" ", "").lower()
    return Counter(a) == Counter(b)


if __name__ == "__main__":
    print(is_anagram("listen", "silent")) 
    print(is_anagram("hello", "world"))   
