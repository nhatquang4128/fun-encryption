import json
from PIL import Image

# RSA keys
e, d, n = 17, 2753, 3233

def decode(image_path):
    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    bits = ""
    for pixel in pixels:
        for channel in pixel:
            bits += str(channel & 1)

    message = ""
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        char = chr(int(byte, 2))
        if char == "\x00":
            break
        message += char

    ciphertext = json.loads(message)
    return ''.join(chr(pow(c, d, n)) for c in ciphertext)

print(decode("Image/output.png"))