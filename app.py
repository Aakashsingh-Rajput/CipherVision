import streamlit as st
from ciphers.caesar import caesar_encrypt
from ciphers.monoalphabetic import mono_encrypt
from ciphers.playfair import playfair_encrypt
from ciphers.hill import hill_encrypt
from ciphers.vigenere import vigenere_encrypt
from ciphers.otp import otp_encrypt
from ciphers.steganography import encode_steg, decode_steg
from ciphers.des import des_encrypt

st.set_page_config(page_title="CipherVision", layout="wide")

st.title("🔐 CipherVision: Visual Encryption Studio")
st.write("A Streamlit-powered interactive tool to visualize classical encryption techniques.")

cipher = st.selectbox(
    "Choose Encryption Technique",
    [
        "Caesar Cipher",
        "Monoalphabetic Cipher",
        "Playfair Cipher",
        "Hill Cipher",
        "Polyalphabetic (Vigenère)",
        "One Time Pad",
        "Steganography",
        "DES Encryption"
    ]
)

input_text = st.text_input("Enter text to encrypt:")

key = st.text_input("Enter key (if required):")

if st.button("Encrypt & Visualize"):
    if cipher == "Caesar Cipher":
        steps, result = caesar_encrypt(input_text, 3)
    
    elif cipher == "Monoalphabetic Cipher":
        steps, result = mono_encrypt(input_text)

    elif cipher == "Playfair Cipher":
        steps, result = playfair_encrypt(input_text, key)

    elif cipher == "Hill Cipher":
        steps, result = hill_encrypt(input_text)

    elif cipher == "Polyalphabetic (Vigenère)":
        steps, result = vigenere_encrypt(input_text, key)

    elif cipher == "One Time Pad":
        steps, result = otp_encrypt(input_text)

    elif cipher == "Steganography":
        uploaded = st.file_uploader("Upload image")
        if uploaded:
            steps, result = encode_steg(uploaded, input_text)
        else:
            st.error("Upload an image first.")
            st.stop()

    elif cipher == "DES Encryption":
        steps, result = des_encrypt(input_text, key)

    st.subheader("Step-by-Step Visualization")
    for s in steps:
        st.write("- " + s)

    st.subheader("Final Encrypted Output")
    st.success(result)
