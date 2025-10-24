import re


def longest_word_length(s: str) -> int:
    words = re.findall(r"[A-Za-z]+", s)
    if not words:
        return 0
    return max(len(w) for w in words)


if __name__ == "__main__":
    inp = "The quick brown fox jumps over the lazy dog"
    print(longest_word_length(inp))
