import pytest
from main import generate_qr_code

def test_generate_qr_code_with_text():
    text = "testing QR code generation"
    path = generate_qr_code(text)
    assert path == "qr_code.png"

def test_generate_qr_code_with_url():
    text = "https://docs.python.org/3/tutorial/venv.html"
    path = generate_qr_code(text)
    assert path == "qr_code.png"

def test_generate_qr_code_empty():
    text = ""
    path = generate_qr_code(text)
    assert path == "qr_code.png"

def test_generate_qr_code_characters():
    text = "!@#$$%^&^&*()"
    path = generate_qr_code(text)
    assert path == "qr_code.png"