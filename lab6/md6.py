MASK = (1 << 64) - 1
Q = [0x7311c2812425cfa0, 0x6432286434aac8e7, 0xb60450e9ef68b7c1, 0xe8fb23908d9f06f1,
     0xdd2e76cba691e5bf, 0x0cd0d63b2c30bc41, 0x1f8ccf6823058f8a, 0x54e5ed5b88e3775d,
     0x4ad12aae0a6d6031, 0x3e7f16bb88222e0d, 0x8af8671d3fb50c2c, 0x995ad1178bd25c31,
     0xc878c1dd04c4b633, 0x3b72066c7a1552ac, 0x0d6f3522631effcb]
RS = [10, 5, 13, 10, 11, 12, 2, 7, 14, 15, 7, 13, 11, 7, 6, 12]
LS = [11, 24, 9, 16, 15, 9, 27, 15, 6, 2, 29, 8, 15, 5, 31, 9]
T0, T1, T2, T3, T4, N = 17, 18, 21, 31, 67, 89


def compress(block, level, index, p, z, d, rounds):
    u = (level << 56) | index
    v = (rounds << 48) | (64 << 40) | (z << 36) | (p << 20) | d
    a = Q + [0] * 8 + [u, v] + block
    s = 0x0123456789abcdef
    for i in range(N, N + rounds * 16):
        step = (i - N) % 16
        if step == 0 and i > N:
            s = (((s << 1) | (s >> 63)) & MASK) ^ (s & 0x7311c2812425cfa0)
        x = s ^ a[i - N] ^ a[i - T0]
        x ^= (a[i - T1] & a[i - T2]) ^ (a[i - T3] & a[i - T4])
        x ^= x >> RS[step]
        a.append(x ^ ((x << LS[step]) & MASK))
    return a[-16:]


def md6(data, d=256):
    rounds = 40 + d // 4
    words = [int.from_bytes(data[i:i + 8].ljust(8, b"\0"), "big") for i in range(0, len(data), 8)]
    bits = len(data) * 8
    level = 1
    while True:
        blocks = max(1, -(-bits // 4096))
        out = []
        for i in range(blocks):
            chunk = words[64 * i:64 * i + 64]
            used = min(4096, bits - 4096 * i) if bits > 4096 * i else 0
            out += compress(chunk + [0] * (64 - len(chunk)), level, i, 4096 - used, int(blocks == 1), d, rounds)
        if blocks == 1:
            return b"".join(w.to_bytes(8, "big") for w in out)[-d // 8:].hex()
        words, bits, level = out, len(out) * 64, level + 1


if __name__ == "__main__":
    print(md6(b"", 256))
    print(md6(b"abc", 256))
    print(md6(b"The quick brown fox jumps over the lazy dog", 256))
