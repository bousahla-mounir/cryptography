#!/usr/bin/env python3
"""
Salsa20 - Working with pycryptodome (8-byte nonce)
"""

from Crypto.Cipher import Salsa20
import os

def test_salsa20_pycryptodome():
    print("=" * 50)
    print("SALSA20 (pycryptodome library)")
    print("=" * 50)
    
    # 32-byte key (256-bit)
    key = os.urandom(32)
    
    # 8-byte nonce (64-bit) - STANDARD for Salsa20
    nonce = os.urandom(8)
    
    print(f"Key:    {key.hex()}")
    print(f"Nonce:  {nonce.hex()}")
    print(f"Nonce length: {len(nonce)} bytes")
    
    cipher = Salsa20.new(key=key, nonce=nonce)
    
    plaintext = b"Salsa20 test message!"
    print(f"Plaintext:  {plaintext}")
    
    ciphertext = cipher.encrypt(plaintext)
    print(f"Ciphertext: {ciphertext.hex()}")
    
    # Decrypt
    cipher2 = Salsa20.new(key=key, nonce=nonce)
    decrypted = cipher2.decrypt(ciphertext)
    print(f"Decrypted:  {decrypted}")
    
    assert plaintext == decrypted
    print("✓ PASSED")

if __name__ == "__main__":
    test_salsa20_pycryptodome()
