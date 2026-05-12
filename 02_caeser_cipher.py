# Caesar cipher function
def encrypt_text(plaintext, n):
    ans = ""

    # Encrypt each character
    for i in range(len(plaintext)):
        ch = plaintext[i]

        # Keep spaces unchanged
        if ch == " ":
            ans += " "

        # Encrypt uppercase letters
        elif ch.isupper():
            ans += chr((ord(ch) + n - 65) % 26 + 65)

        # Encrypt lowercase letters
        else:
            ans += chr((ord(ch) + n - 97) % 26 + 97)

    return ans

# Input text
plaintext = "HELLO EVERYONE"
n = 1

# Print result
print("Plain Text is :", plaintext)
print("Shift pattern is :", str(n))
print("Cipher Text is :", encrypt_text(plaintext, n))