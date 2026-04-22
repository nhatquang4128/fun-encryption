# RSA Steganography

Encrypts messages using RSA and hides the ciphertext inside images using LSB (Least Significant Bit) steganography.

Each bit of the encrypted message is embedded in the least significant bit of the RGB channels of a PNG image. The change is invisible to the human eye but can be extracted programmatically.

## How it works

1. `RSA.py` — Encrypts a plaintext message using RSA (public key) and decrypts it (private key) to verify correctness
2. `Steg.py` — Takes the RSA ciphertext and hides it inside an image using LSB encoding
3. `decode_steg.py` — Extracts the hidden ciphertext from the image and decrypts it back to plaintext

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Create an `Image/` directory and place your input image inside it:

```bash
mkdir Image
```

Encode a message into an image:

```bash
python Steg.py
```

Decode the hidden message:

```bash
python decode_steg.py
```

## Notes

- Output must be saved as PNG. JPEG compression destroys LSB data.
- The RSA keys used here are small and for demonstration purposes only. Not suitable for real encryption.