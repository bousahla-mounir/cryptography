#!/usr/bin/env python3
"""
RSA Example - Simulating Malware Use
"""

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
import os

def generate_rsa_key():
    """Generate RSA key pair (like malware would)"""
    # Generate private key
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    
    # Get public key
    public_key = private_key.public_key()
    
    return private_key, public_key

def encrypt_with_public_key(public_key, data):
    """Encrypt data (like malware encrypting a symmetric key)"""
    ciphertext = public_key.encrypt(
        data,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return ciphertext

def decrypt_with_private_key(private_key, ciphertext):
    """Decrypt data (like malware decrypting)"""
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return plaintext

# Simulate ransomware: encrypt symmetric key with RSA
print("RSA in Malware Simulation")
print("-" * 40)

# Malware generates RSA key pair
priv_key, pub_key = generate_rsa_key()

# Malware uses symmetric encryption for files
symmetric_key = os.urandom(32)  # 256-bit AES key

# Encrypt symmetric key with RSA public key
encrypted_key = encrypt_with_public_key(pub_key, symmetric_key)
encrypted_key2 = encrypt_with_public_key(pub_key, symmetric_key)

print(f"Symmetric Key: {symmetric_key.hex()}")
print(f"Encrypted Key (RSA): {encrypted_key.hex()[:32]}...")
print(f"Encrypted Key (RSA): {encrypted_key2.hex()}")

# Malware decrypts (only with private key)
decrypted_key = decrypt_with_private_key(priv_key, encrypted_key)
decrypted_key2 = decrypt_with_private_key(priv_key, encrypted_key2)

print(f"Decrypted Key: {decrypted_key.hex()}")
print(f"Decrypted Key2: {decrypted_key2.hex()}")

print(f"Keys match: {symmetric_key == decrypted_key}")

# Note: In real malware, the private key might be hardcoded
# or generated on the victim's machine
