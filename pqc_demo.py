import os, textwrap
import oqs
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

#ML-KEM (Kyber) key exchange + AES encryption

kem = "ML-KEM-768"

# Bob generates a keypair
bob = oqs.KeyEncapsulation(kem)
bob_pk = bob.generate_keypair()

# Alice encapsulates a shared secret with Bob's public key
alice = oqs.KeyEncapsulation(kem)
ciphertext, secret_alice = alice.encap_secret(bob_pk)

# Bob decapsulates to get the same secret
secret_bob = bob.decap_secret(ciphertext)
assert secret_alice == secret_bob

# Encrypt a real message with AES-GCM using the shared secret
msg = "Hello, post-quantum world!"
aes = AESGCM(secret_alice[:32])
nonce = os.urandom(12)
encrypted = aes.encrypt(nonce, msg.encode(), None)
decrypted = AESGCM(secret_bob[:32]).decrypt(nonce, encrypted, None).decode()

print(f"Algorithm:  {kem}")
print(f"Plaintext:  {msg}")
print(f"Decrypted:  {decrypted}")
print(f"Match:      {msg == decrypted}\n")

# Show how opaque the key material looks 

print(f"Public key size:  {len(bob_pk):,} bytes")
print(f"Ciphertext size:  {len(ciphertext):,} bytes")
print(f"Shared secret:    {len(secret_alice)} bytes ({len(secret_alice)*8}-bit)\n")

print("── Bob's public key (first 512 bytes, hex) ──")
print(textwrap.fill(bob_pk[:512].hex(), width=72))

print("\n── Shared secret (full, hex) ──")
print(secret_alice.hex())

print("\n── KEM ciphertext (first 256 bytes, hex) ──")
print(textwrap.fill(ciphertext[:256].hex(), width=72))
