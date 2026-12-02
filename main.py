import segno
import streamlit as st


def main():
    '''
    Main function to run the steamlit web app.
    '''

    st.title("QR Code Generator")
    st.write("Welcome to the QR generator app.")
    st.write("This app allows you to generate QR codes for any text or URL.")

    text = st.text_input("Enter the data for the QR code:")
    if st.button("Generate QR Code"):
        display_qr_code(text)

def display_qr_code(text: str):
    '''
    display the generated QR code image with the given text or link if the text is not empty.
    else display a warning message to the user.

    param text: The text or link to generate the QR code.
    '''

    if text:
        qr_code_path = generate_qr_code(text)
        st.image(qr_code_path)
    else:
        st.warning("Please enter text or a link to generate a QR code.")

def generate_qr_code(text: str) -> str:
    '''
    generate a QR code image with the given text or link and save it as a PNG file.

    param text: The text or link to generate the QR code.
    return: file path to the generated QR code image.
    '''
    
    qr = segno.make(text)
    qr.save("qr_code.png", scale=10)
    return "qr_code.png"

if __name__ == "__main__":
    main()