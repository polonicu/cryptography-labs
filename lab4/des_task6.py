import random

E = [32, 1, 2, 3, 4, 5,
     4, 5, 6, 7, 8, 9,
     8, 9, 10, 11, 12, 13,
     12, 13, 14, 15, 16, 17,
     16, 17, 18, 19, 20, 21,
     20, 21, 22, 23, 24, 25,
     24, 25, 26, 27, 28, 29,
     28, 29, 30, 31, 32, 1]


def read_bits(name, length):
    while True:
        value = input(f"{name} ({length} biți, Enter = aleatoriu): ").replace(" ", "")
        if value == "":
            value = "".join(random.choice("01") for _ in range(length))
            print(f"{name} generat: {value}")
            return value
        if len(value) == length and set(value) <= {"0", "1"}:
            return value
        print(f"Valoare invalidă. Introdu exact {length} cifre de 0 și 1.")


def groups(bits, size):
    return " ".join(bits[i:i + size] for i in range(0, len(bits), size))


def main():
    print("Sarcina 2.6: se dau Ki și Ri-1, de calculat B1B2B3B4B5B6B7B8 = Ki xor E(Ri-1)\n")
    print("Tabelul de expansiune E:")
    for i in range(0, 48, 6):
        print(" ".join(f"{x:2d}" for x in E[i:i + 6]))
    print()

    k = read_bits("Ki", 48)
    r = read_bits("Ri-1", 32)

    print("\nRi-1    =", groups(r, 4))
    er = "".join(r[p - 1] for p in E)
    print("\nPasul 1. Expansiunea E(Ri-1):")
    for i in range(48):
        print(f"  bitul {i + 1:2d} al E(Ri-1) = bitul {E[i]:2d} al Ri-1 = {er[i]}")
    print("E(Ri-1) =", groups(er, 6))

    b = "".join("1" if x != y else "0" for x, y in zip(k, er))
    print("\nPasul 2. Ki xor E(Ri-1):")
    print("Ki      =", groups(k, 6))
    print("E(Ri-1) =", groups(er, 6))
    print("xor     =", groups(b, 6))

    print("\nRezultat:")
    for j in range(8):
        print(f"B{j + 1} = {b[6 * j:6 * j + 6]}")
    print("B1B2B3B4B5B6B7B8 =", b)


if __name__ == "__main__":
    main()
