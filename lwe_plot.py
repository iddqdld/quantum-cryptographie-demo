"""
Visual: what an attacker sees vs what Alice sees.
Run after lwe_demo.py — reuses the same LWE logic.
"""
import numpy as np
import matplotlib.pyplot as plt

n = 8
q = 127
N = int(1.1 * n * np.log(q))
SIGMA = 1.0

def noise():
    return round(np.random.randn() * SIGMA**2) % q

secret = np.random.randint(0, q, size=n)
pub_key = []
for _ in range(N):
    a = np.random.randint(0, q, size=n)
    b = (np.dot(a, secret) + noise()) % q
    pub_key.append((a, b))

def encrypt_bit(bit):
    r = np.random.randint(0, 2, N)
    sum_a = sum(r[i] * pub_key[i][0] for i in range(N)) % q
    sum_b = sum(r[i] * pub_key[i][1] for i in range(N))
    return (sum_a, (bit * (q // 2) + sum_b) % q)

msg = "test of the plot"
bits = [(ord(c) >> s) & 1 for c in msg for s in range(7, -1, -1)]
ciphertexts = [encrypt_bit(b) for b in bits]

# what an attacker sees: raw b values from ciphertext
raw_b = [ct[1] for ct in ciphertexts]

# what Alice sees: (b - <a, secret>) mod q  →  clusters at 0 and q//2
decrypted_vals = [(ct[1] - np.dot(ct[0], secret)) % q for ct in ciphertexts]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

ax1.scatter(range(len(raw_b)), raw_b, c="gray", s=18, alpha=0.7)
ax1.set_title("Attacker's view (no key)")
ax1.set_xlabel("bit index")
ax1.set_ylabel("ciphertext b value")
ax1.set_ylim(-5, q + 5)
ax1.axhline(q // 2, color="red", ls="--", alpha=0.3, label=f"q/2 = {q//2}")
ax1.legend()

colors = ["#2196F3" if b == 0 else "#FF5722" for b in bits]
ax2.scatter(range(len(decrypted_vals)), decrypted_vals, c=colors, s=18, alpha=0.7)
ax2.set_title("Alice's view (with secret key)")
ax2.set_xlabel("bit index")
ax2.set_ylabel("(b - <a,s>) mod q")
ax2.set_ylim(-5, q + 5)
ax2.axhline(0, color="#2196F3", ls="--", alpha=0.2)
ax2.axhline(q // 2, color="#FF5722", ls="--", alpha=0.2)
ax2.scatter([], [], c="#2196F3", s=30, label="bit = 0")
ax2.scatter([], [], c="#FF5722", s=30, label=f"bit = 1  (cluster near q/2 = {q//2})")
ax2.legend()

plt.suptitle(f'LWE Encryption — "{msg}"', fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("lwe_plot.png", dpi=200)
plt.show()
print("Saved to lwe_plot.png")
