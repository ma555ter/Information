#!/usr/bin/env python3
def encode_hamming_7_4(d):
    d1, d2, d3, d4 = d
    return [d1 ^ d2 ^ d4, d1 ^ d3 ^ d4, d1, d2 ^ d3 ^ d4, d2, d3, d4]

def decode_hamming_7_4(w):
    c = list(w)
    s1 = c[0] ^ c[2] ^ c[4] ^ c[6]
    s2 = c[1] ^ c[2] ^ c[5] ^ c[6]
    s3 = c[3] ^ c[4] ^ c[5] ^ c[6]
    syn = s1 + s2 * 2 + s3 * 4
    if syn:
        c[syn - 1] ^= 1
    return [c[2], c[4], c[5], c[6]], syn

msg = [1, 0, 1, 1]
enc = encode_hamming_7_4(msg)
bad = list(enc)
bad[4] ^= 1
dec, pos = decode_hamming_7_4(bad)
print(f"Input: {msg} -> Z7 Code: {enc} -> Error pos {pos} fixed -> {dec}")
