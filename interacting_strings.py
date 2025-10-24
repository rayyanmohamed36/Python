from itertools import zip_longest


def interact(s1: str, s2: str) -> str:
    out = []
    for a, b in zip_longest(s1, s2, fillvalue="0"):
        if a == "0" or b == "0":
            out.append("0")
        elif a == "+" and b == "+":
            out.append("+")
        elif a == "-" and b == "-":
            out.append("-")
        else:
            out.append("0")
    return "".join(out)


if __name__ == "__main__":
    print(interact("--++--", "++--++")) 
    print(interact("-+-+-+", "-+-+-+"))  
    print(interact("-++-", "-+-+"))      
