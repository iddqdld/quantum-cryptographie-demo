"""
LWE encryption, math behind post-quantum crypto.
https://quantum.cloud.ibm.com/learning/en/courses/quantum-safe-cryptography
"""
import numpy as np

n = 8                              # vector dimension
q = 127                            # modulus
N = int(1.1 * n * np.log(q))      # number of samples
SIGMA = 1.0                        # noise level

def noise():
    return round(np.random.randn() * SIGMA**2) % q

# main part key gen
# private key: random secret vector s
# public key:  samples (a, b) where b = <a,s> + noise mod q
secret = np.random.randint(0, q, size=n) # secret is a list of int from 0 to q-1 (random numbers) there will be 8 int in our case n=8
pub_key = []
for _ in range(N):
    a = np.random.randint(0, q, size=n)
    b = (np.dot(a, secret) + noise()) % q
    pub_key.append((a, b))

#encrypt 1 bit
def encrypt_bit(bit):
    r = np.random.randint(0, 2, N)              # random mask
    sum_a = sum(r[i] * pub_key[i][0] for i in range(N)) % q
    sum_b = sum(r[i] * pub_key[i][1] for i in range(N))
    return (sum_a, (bit * (q // 2) + sum_b) % q)

#decrypt 1 bit
def decrypt_bit(ct):
    a, b = ct
    diff = (b - np.dot(a, secret)) % q
    return round(2 * diff / q) % 2

#encode str as bits
def to_bits(text):
    return [(ord(c) >> s) & 1 for c in text for s in range(7, -1, -1)]
#decode str
def from_bits(bits):
    chars = []
    for i in range(0, len(bits), 8):
        chars.append(chr(sum(b << (7 - j) for j, b in enumerate(bits[i:i+8]))))
    return "".join(chars)


msg = "ECE B3 Cyb Gr2"
print(f"Plaintext:  {msg}")

ciphertexts = [encrypt_bit(b) for b in to_bits(msg)]
print(f"Encrypted:  {len(ciphertexts)} ciphertext pairs")
for i, (a, b) in enumerate(ciphertexts[:5]):
    print(f"  [{i}] a={list(a)}, b={b}")
print("-" * 60)
print(ciphertexts)
print("-" * 60)

recovered = from_bits([decrypt_bit(ct) for ct in ciphertexts])
print(f"Decrypted:  {recovered}")
assert recovered == msg, "decryption failed"
print("OK — round-trip successful")
