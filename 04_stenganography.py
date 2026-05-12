from PIL import Image
import stepic

# Encryption
original_img = Image.open('img1.jpg')

encoded_img = stepic.encode(original_img, b'Network Security')

encoded_img.save('img2.png')

# Decryption
decoded_img = Image.open('img2.png')

secret = stepic.decode(decoded_img)

print(secret)