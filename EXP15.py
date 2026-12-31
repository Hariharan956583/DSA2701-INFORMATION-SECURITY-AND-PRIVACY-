from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)

nonce = os.urandom(12)
message = b"Confidential Information"

encrypted = aes.encrypt(nonce, message, None)
decrypted = aes.decrypt(nonce, encrypted, None)

print("Original:", message.decode())
print("Encrypted:", encrypted.hex())
print("Decrypted:", decrypted.decode())
