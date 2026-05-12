# Import hashlib library
import hashlib

# ---------- SHA256 ----------
text1 = "Network Security"

# Convert string to bytes and generate SHA256 hash
result1 = hashlib.sha256(text1.encode())

# Print SHA256 hash value
print("SHA256 Hash:")
print(result1.hexdigest())

print("--------------------------------")

# ---------- SHA384 ----------
text2 = "Cryptography"

# Generate SHA384 hash
result2 = hashlib.sha384(text2.encode())

# Print SHA384 hash value
print("SHA384 Hash:")
print(result2.hexdigest())

print("--------------------------------")

# ---------- SHA224 ----------
text3 = "Cybersecurity"

# Generate SHA224 hash
result3 = hashlib.sha224(text3.encode())

# Print SHA224 hash value
print("SHA224 Hash:")
print(result3.hexdigest())

print("--------------------------------")

# ---------- SHA512 ----------
text4 = "Hello World"

# Generate SHA512 hash
result4 = hashlib.sha512(text4.encode())

# Print SHA512 hash value
print("SHA512 Hash:")
print(result4.hexdigest())