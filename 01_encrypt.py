from cryptography.fernet import Fernet

# Original message
message = "hello world"

# Generate secret key
key = Fernet.generate_key()

# Create Fernet object
fernet = Fernet(key)

# Encrypt message
encMessage = fernet.encrypt(message.encode())

# Print encrypted message
print("Original:", message)
print("Encrypted:", encMessage)

# Decrypt message
decMessage = fernet.decrypt(encMessage).decode()

# Print decrypted message
print("Decrypted:", decMessage)