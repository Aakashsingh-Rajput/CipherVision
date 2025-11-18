from PIL import Image
import streamlit as st

def encode_steg(image_file, message):
    img = Image.open(image_file)
    encoded = img.copy()
    pixels = encoded.load()

    binary = ''.join(format(ord(i), '08b') for i in message)
    binary += '1111111111111110'  # end flag

    idx = 0
    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            if idx < len(binary):
                pixels[i, j] = (r & ~1 | int(binary[idx]), g, b)
                idx += 1

    path = "assets/encoded.png"
    encoded.save(path)

    return [f"Message hidden in image. Saved at {path}"], path

def decode_steg(image_file):
    img = Image.open(image_file)
    pixels = img.load()

    binary = ""
    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            binary += str(r & 1)

    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    message = ""

    for c in chars:
        if c == "11111110":
            break
        message += chr(int(c, 2))

    return ["Message extracted"], message
