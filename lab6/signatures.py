import math
import os
import secrets

from md6 import md6

P = int(
    "323170060713110073001535134778251633624880571334890751745884"
    "34139269806834136210002792056362640164685458556357935330816928"
    "82902308057347262527355474246124574102620252791657297286270630"
    "03252634282131457669314142236542209411113486299916574782680342"
    "30553086349050635557712219187890332729569696129743856241741236"
    "23722519734640269185579776797682301462539793305801522685873076"
    "11975324364674758554607150438968449403661304976978128542959586"
    "59597567051283852132784468522925504568272879113720098931873959"
    "14337417583782600027803497319855206060753323412260325468408812"
    "0031105907484281003994966956119696956248629032338072839127039"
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


def rsa_signature(message):
    print("=" * 30, "Semnătura RSA (MD6-256)", "=" * 30)
    h_hex = md6(message, 256)
    h = int(h_hex, 16)
    print("h = MD6-256(m) =", h_hex)
    print("h (zecimal) =", h)
    e = 65537
    while True:
        p = random_prime(1536)
        q = random_prime(1536)
        n = p * q
        phi = (p - 1) * (q - 1)
        if p != q and n.bit_length() >= 3072 and math.gcd(e, phi) == 1:
            break
    d = pow(e, -1, phi)
    print("p =", p)
    print("q =", q)
    print("n = p*q =", n)
    print("biți n =", n.bit_length())
    print("phi(n) =", phi)
    print("e =", e)
    print("d = e^-1 mod phi(n) =", d)
    s = pow(h, d, n)
    print("semnătura s = h^d mod n =", s)
    h2 = pow(s, e, n)
    print("h' = s^e mod n =", h2)
    print("semnătura validă:", h2 == h)


def elgamal_signature(message):
    print("\n" + "=" * 30, "Semnătura ElGamal (MD6-128)", "=" * 30)
    h_hex = md6(message, 128)
    h = int(h_hex, 16)
    print("h = MD6-128(m) =", h_hex)
    print("h (zecimal) =", h)
    print("p =", P)
    print("g =", G)
    x = secrets.randbelow(P - 3) + 2
    y = pow(G, x, P)
    print("cheia privată x =", x)
    print("cheia publică y = g^x mod p =", y)
    while True:
        k = secrets.randbelow(P - 3) + 2
        if math.gcd(k, P - 1) == 1:
            break
    print("k aleatoriu, cmmdc(k, p-1) = 1:", k)
    r = pow(G, k, P)
    s = ((h - x * r) * pow(k, -1, P - 1)) % (P - 1)
    print("r = g^k mod p =", r)
    print("s = (h - x*r) * k^-1 mod (p-1) =", s)
    left = pow(G, h, P)
    right = (pow(y, r, P) * pow(r, s, P)) % P
    print("g^h mod p =", left)
    print("y^r * r^s mod p =", right)
    print("semnătura validă:", 0 < r < P and left == right)


if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "message.txt")
    with open(path, "rb") as f:
        m = f.read()
    print("Mesajul m (din lucrarea nr. 2):\n")
    print(m.decode("utf-8"))
    rsa_signature(m)
    elgamal_signature(m)
