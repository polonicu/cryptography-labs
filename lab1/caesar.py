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


def read_text(prompt):
    while True:
        text, bad = normalize(input(prompt))
        if bad is not None:
            print(f"Caracter invalid: '{bad}'. Sunt permise doar literele A-Z, a-z, Ă Â Î Ș Ț, ă â î ș ț și spațiul.")
        elif not text:
            print("Textul nu poate fi gol.")
        else:
            return text


def read_key():
    while True:
        value = input("Cheia (1-30): ").strip()
        if value.isdigit() and 1 <= int(value) <= 30:
            return int(value)
        print("Cheie invalidă. Cheia trebuie să fie un număr întreg între 1 și 30.")


def read_keyword():
    while True:
        word, bad = normalize(input("Cheia 2 (cuvânt, minim 7 litere): "))
        if bad is not None:
            print(f"Caracter invalid: '{bad}'. Cheia 2 poate conține doar litere ale alfabetului român.")
        elif len(word) < 7:
            print("Cheia 2 trebuie să aibă cel puțin 7 litere.")
        else:
            return word


def permuted_alphabet(keyword):
    result = []
    for ch in keyword + "".join(ALPHABET):
        if ch not in result:
            result.append(ch)
    return result


def caesar(text, k, alphabet):
    return "".join(alphabet[(alphabet.index(ch) + k) % N] for ch in text)


def main():
    while True:
        print("\n1. Cifrul Cezar")
        print("2. Cifrul Cezar cu 2 chei")
        print("0. Ieșire")
        task = input("Alege: ").strip()
        if task == "0":
            break
        if task not in ("1", "2"):
            print("Opțiune invalidă. Alege 0, 1 sau 2.")
            continue
        op = ""
        while op not in ("c", "d"):
            op = input("Criptare (c) sau decriptare (d): ").strip().lower()
        k = read_key()
        alphabet = ALPHABET
        if task == "2":
            alphabet = permuted_alphabet(read_keyword())
            print("Alfabetul permutat:", " ".join(alphabet))
        if op == "c":
            text = read_text("Mesajul: ")
            print("Criptograma:", caesar(text, k, alphabet))
        else:
            text = read_text("Criptograma: ")
            print("Mesajul:", caesar(text, -k, alphabet))


if __name__ == "__main__":
    main()
