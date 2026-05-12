import string

# Store alphabets
all_letters = string.ascii_letters

# Create encryption dictionary
dict1 = {}
key = 4

for i in range(len(all_letters)):
    dict1[all_letters[i]] = all_letters[(i + key) % len(all_letters)]

# Original text
plain_txt = "I am studying Data Encryption"

cipher_txt = []

# Encrypt text
for char in plain_txt:
    if char in all_letters:
        cipher_txt.append(dict1[char])
    else:
        cipher_txt.append(char)

cipher_txt = "".join(cipher_txt)

print("Cipher Text is:", cipher_txt)

# Create decryption dictionary
dict2 = {}

for i in range(len(all_letters)):
    dict2[all_letters[i]] = all_letters[(i - key) % len(all_letters)]

decrypt_txt = []

# Decrypt text
for char in cipher_txt:
    if char in all_letters:
        decrypt_txt.append(dict2[char])
    else:
        decrypt_txt.append(char)

decrypt_txt = "".join(decrypt_txt)

print("Recovered plain text:", decrypt_txt)