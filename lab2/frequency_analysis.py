import os

ENGLISH = {"A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25, "E": 12.7, "F": 2.23, "G": 2.01, "H": 6.09,
           "I": 6.97, "J": 0.15, "K": 0.77, "L": 4.03, "M": 2.41, "N": 6.75, "O": 7.51, "P": 1.93,
           "Q": 0.09, "R": 5.99, "S": 6.33, "T": 9.06, "U": 2.76, "V": 0.98, "W": 2.36, "X": 0.15,
           "Y": 1.97, "Z": 0.07}

STEPS = [
    ("WQV", "THE"),
    ("T", "A"),
    ("XG", "IN"),
    ("NC", "OF"),
    ("TGO", "AND"),
    ("RTP", "WAS"),
    ("HIFUWNSNJF", "CRYPTOLOGY"),
    ("ATPXP", "BASIS"),
    ("ZNPW", "MOST"),
    ("ZTLXGJ", "MAKING"),
    ("DPVO", "USED"),
    ("KTIXVO", "VARIED"),
    ("VYTZUSV", "EXAMPLE"),
    ("EDPW", "JUST"),
    ("WVHQGXBDVP", "TECHNIQUES"),
    ("TDWQNIXMVO", "AUTHORIZED"),
]


def decrypt(text, key):
    result = []
    for ch in text:
        up = ch.upper()
        if up in key:
            result.append(key[up] if ch.isupper() else key[up].lower())
        elif up.isalpha():
            result.append("_")
        else:
            result.append(ch)
    return "".join(result)


def main():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ciphertext.txt")
    with open(path, encoding="utf-8") as f:
        text = f.read()

    counts = {}
    for ch in text.upper():
        if "A" <= ch <= "Z":
            counts[ch] = counts.get(ch, 0) + 1
    total = sum(counts.values())
    cipher_order = sorted(counts, key=counts.get, reverse=True)
    english_order = sorted(ENGLISH, key=ENGLISH.get, reverse=True)

    print("Frecvența literelor în criptogramă:")
    for ch in cipher_order:
        print(f"{ch}: {counts[ch]:4d}  {100 * counts[ch] / total:5.2f}%")

    print("\nComparație cu frecvența limbii engleze:")
    for i, ch in enumerate(cipher_order):
        print(f"{ch} {100 * counts[ch] / total:5.2f}%   {english_order[i]} {ENGLISH[english_order[i]]:5.2f}%")

    key = {}
    for cipher_word, plain_word in STEPS:
        for c, p in zip(cipher_word, plain_word):
            key[c] = p
        print(f"\n{cipher_word} -> {plain_word}")
        print(decrypt(text, key)[:300])

    print("\nCheia reconstituită:")
    print("Text clar:  ", " ".join(sorted(key.values())))
    print("Criptogramă:", " ".join(sorted(key, key=key.get)))

    print("\nMesajul decriptat:\n")
    print(decrypt(text, key))


if __name__ == "__main__":
    main()
