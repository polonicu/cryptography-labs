import hashlib
import secrets

MESSAGE = "Turcanu Nicolae"

P = int(
    "3231700607131100730015351347782516336248805713348907517458843413926"
    "980683413621000279205636264016468545855635793533081692882902308057347"
    "262527355474246124574102620252791657297286270630032526342821314576693"
    "141422365422094111134862999165747826803423055308634905063555771221918"
    "789033272956969612974385624174123623722519734640269185579776797682301"
    "462539793305801522685873076119753243646747585546071504389684494036613"
    "049769781285429595865959756705128385213278446852292550456827287911372"
    "009893187395914337417583782600027803497319855206060753323412260325468"
    "4088120031105907484281003994966956119696956248629032338072839127039"
)
G = 2


def is_prime(n):
    if n < 2:
        return False
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(40):
        x = pow(secrets.randbelow(n - 3) + 2, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits):
    while True:
        n = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(n):
            return n


def message_to_number(text):
    hex_text = text.encode("ascii").hex()
    print("m (text)        =", text)
    print("m (hex ASCII)   =", hex_text)
    m = int(hex_text, 16)
    print("m (zecimal)     =", m)
    return m


def number_to_message(m):
    return bytes.fromhex(format(m, "x")).decode("ascii")


def rsa():
    print("=" * 30, "RSA", "=" * 30)
    m = message_to_number(MESSAGE)
    e = 65537
    while True:
        p = random_prime(1024)
        q = random_prime(1024)
        n = p * q
        phi = (p - 1) * (q - 1)
        if p != q and n.bit_length() >= 2048 and phi % e != 0:
            break
    d = pow(e, -1, phi)
    print("p =", p)
    print("q =", q)
    print("n = p*q =", n)
    print("biți n =", n.bit_length())
    print("phi(n) = (p-1)(q-1) =", phi)
    print("e =", e)
    print("d = e^-1 mod phi(n) =", d)
    c = pow(m, e, n)
    print("c = m^e mod n =", c)
    m2 = pow(c, d, n)
    print("m' = c^d mod n =", m2)
    print("mesaj decriptat =", number_to_message(m2))


def elgamal():
    print("\n" + "=" * 30, "ElGamal", "=" * 30)
    m = message_to_number(MESSAGE)
    print("p =", P)
    print("g =", G)
    x = secrets.randbelow(P - 3) + 2
    y = pow(G, x, P)
    print("cheia privată x =", x)
    print("cheia publică y = g^x mod p =", y)
    k = secrets.randbelow(P - 3) + 2
    print("k aleatoriu =", k)
    a = pow(G, k, P)
    b = (pow(y, k, P) * m) % P
    print("a = g^k mod p =", a)
    print("b = y^k * m mod p =", b)
    s = pow(a, x, P)
    m2 = (b * pow(s, -1, P)) % P
    print("s = a^x mod p =", s)
    print("m' = b * s^-1 mod p =", m2)
    print("mesaj decriptat =", number_to_message(m2))


def diffie_hellman():
    print("\n" + "=" * 30, "Diffie-Hellman", "=" * 30)
    print("p =", P)
    print("g =", G)
    a = secrets.randbelow(P - 3) + 2
    b = secrets.randbelow(P - 3) + 2
    print("a (secretul Alisei) =", a)
    print("b (secretul lui Bob) =", b)
    A = pow(G, a, P)
    B = pow(G, b, P)
    print("A = g^a mod p =", A)
    print("B = g^b mod p =", B)
    ka = pow(B, a, P)
    kb = pow(A, b, P)
    print("Alisa: K = B^a mod p =", ka)
    print("Bob:   K = A^b mod p =", kb)
    print("cheile coincid:", ka == kb)
    key = hashlib.sha256(ka.to_bytes((ka.bit_length() + 7) // 8, "big")).hexdigest()
    print("cheia AES-256 = SHA-256(K) =", key)
    print("cheia AES-256 (zecimal) =", int(key, 16))


if __name__ == "__main__":
    rsa()
    elgamal()
    diffie_hellman()
