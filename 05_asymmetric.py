# Asymmetric Encryption using RSA

# Import required modules
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes

# Generate RSA private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Generate public key
public_key = private_key.public_key()

# Convert private key into PEM format
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.TraditionalOpenSSL,
    encryption_algorithm=serialization.NoEncryption()
)

# Convert public key into PEM format
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

# Print keys
print("Private Key:")
print(private_pem.decode())

print("\nPublic Key:")
print(public_pem.decode())

# Function to encrypt message
def encrypt_message(message, public_key):

    encrypted = public_key.encrypt(
        message.encode(),

        # OAEP padding for security
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return encrypted

# Function to decrypt message
def decrypt_message(encrypted_message, private_key):

    decrypted = private_key.decrypt(
        encrypted_message,

        # Same padding used during encryption
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return decrypted.decode()

# Original message
message = "Hello, this is a secret message!"

# Encrypt message
encrypted_msg = encrypt_message(message, public_key)

print("\nEncrypted Message:")
print(encrypted_msg)

# Decrypt message
decrypted_msg = decrypt_message(encrypted_msg, private_key)

print("\nDecrypted Message:")
print(decrypted_msg)