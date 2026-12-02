import streamlit as st
import segno

def main():
    st.title("QR Code Generator")
    st.write("Welcome to the QR generator app.")
    st.write("This app allows you to generate QR codes for any text or URL.")

    text = st.text_input("Enter the data for the QR code:")
    if st.button("Generate QR Code"):
        display_qr_code(text)

def display_qr_code(text):
    if text:
        qr_code_path = generate_qr_code(text)
        st.image(qr_code_path)
    else:
        st.warning("Please enter text or a link to generate a QR code.")

def generate_qr_code(text):
    qr = segno.make(text)
    qr.save("qr_code.png", scale=10)
    return "qr_code.png"

if __name__ == "__main__":
    main()