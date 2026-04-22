import json
from PIL import Image

encrypted = [641, 2185, 2235, 2923, 2412, 1632, 884, 1230, 1992, 487, 2185, 2160, 1992, 1107, 3179, 2235, 1992, 2170, 1313, 2170, 1313]
cipher_str = json.dumps(encrypted)


def encode(image_path, message, output_path):
    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    message += "\x00"
    bits = ''.join(format(ord(c), '08b') for c in message)

    if len(bits) > len(pixels) * 3:
        raise ValueError("Message too long for this image")

    new_pixels = []
    bit_index = 0

    for pixel in pixels:
        r, g, b = pixel
        channels = [r, g, b]

        for i in range(3):
            if bit_index < len(bits):
                channels[i] = (channels[i] & ~1) | int(bits[bit_index])
                bit_index += 1

        new_pixels.append(tuple(channels))

    img.putdata(new_pixels)
    img.save(output_path)
    print(f"Message hidden in {output_path}")

# Call the function
encode("Image/Testdata.jpg", cipher_str, "Image/output.png")