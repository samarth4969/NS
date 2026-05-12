# Symmetric Encryption using AES

import os
from Crypto.Cipher import AES

# Generate a random 32-byte key
key = os.urandom(32)

# Original message
plaintext = b'This is a secret message'

# Create AES cipher object
cipher = AES.new(key, AES.MODE_EAX)

# Encrypt the message
ciphertext, tag = cipher.encrypt_and_digest(plaintext)

# Create cipher again for decryption
cipher = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)

# Decrypt the message
decrypted_message = cipher.decrypt(ciphertext)

# Print decrypted message
print(decrypted_message)