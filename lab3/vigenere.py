ALPHABET = ["A", "Ă", "Â", "B", "C", "D", "E", "F", "G", "H", "I", "Î", "J", "K", "L", "M",
            "N", "O", "P", "Q", "R", "S", "Ș", "T", "Ț", "U", "V", "W", "X", "Y", "Z"]
N = 31
VARIANTS = {"Ş": "Ș", "Ţ": "Ț", "ş": "Ș", "ţ": "Ț"}


def normalize(text):
    result = []
    for ch in text:
        if ch == " ":
            continue
        ch = VARIANTS.get(ch, ch).upper()
        if ch not in ALPHABET:
            return None, ch
        result.append(ch)
    return "".join(result), None


def read_letters(prompt, min_len):
    while True:
        text, bad = normalize(input(prompt))
        if bad is not None:
            print(f"Caracter invalid: '{bad}'. Sunt permise doar literele A-Z, a-z, Ă Â Î Ș Ț, ă â î ș ț.")
        elif len(text) < min_len:
            print(f"Lungimea trebuie să fie de cel puțin {min_len} litere.")
        else:
            return text


def vigenere(text, key, sign):
    result = []
    for i, ch in enumerate(text):
        m = ALPHABET.index(ch)
        k = ALPHABET.index(key[i % len(key)])
        result.append(ALPHABET[(m + sign * k) % N])
    return "".join(result)


def main():
    while True:
        op = input("\nCriptare (c), decriptare (d) sau ieșire (0): ").strip().lower()
        if op == "0":
            break
        if op not in ("c", "d"):
            print("Opțiune invalidă. Alege c, d sau 0.")
            continue
        key = read_letters("Cheia (minim 7 litere): ", 7)
        if op == "c":
            text = read_letters("Mesajul: ", 1)
            print("Criptograma:", vigenere(text, key, 1))
        else:
            text = read_letters("Criptograma: ", 1)
            print("Mesajul:", vigenere(text, key, -1))


if __name__ == "__main__":
    main()
