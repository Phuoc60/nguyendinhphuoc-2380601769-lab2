from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher

app = Flask(__name__)

#CAESAR CIPHER ALGORITHM
caesar_cipher = CaesarCipher()

@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = int(data['key'])
    return jsonify({'encrypted_message': caesar_cipher.encrypt_text(plain_text, key)})

@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = int(data['key'])
    return jsonify({'decrypted_message': caesar_cipher.decrypt_text(cipher_text, key)})

#main function
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
