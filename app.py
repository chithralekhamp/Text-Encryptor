import os
import base64
from flask import Flask, render_template, request, jsonify
from Crypto.Cipher import AES, DES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad

app = Flask(__name__)

# Mock Keys (In a real app, these should be securely stored or user-provided)
AES_KEY = b'Sixteen byte key' # Must be 16, 24, or 32 bytes
DES_KEY = b'8bytekey'        # Must be 8 bytes

# Generate RSA Keys for the session
rsa_key = RSA.generate(2048)
public_key = rsa_key.publickey()

def encrypt_text(text, algo):
    data = text.encode('utf-8')
    if algo == 'AES':
        cipher = AES.new(AES_KEY, AES.MODE_CBC)
        ct_bytes = cipher.encrypt(pad(data, AES.block_size))
        return base64.b64encode(cipher.iv + ct_bytes).decode('utf-8')
    
    elif algo == 'DES':
        cipher = DES.new(DES_KEY, DES.MODE_CBC)
        ct_bytes = cipher.encrypt(pad(data, DES.block_size))
        return base64.b64encode(cipher.iv + ct_bytes).decode('utf-8')
    
    elif algo == 'RSA':
        cipher_rsa = PKCS1_OAEP.new(public_key)
        return base64.b64encode(cipher_rsa.encrypt(data)).decode('utf-8')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    content = request.json
    result = encrypt_text(content['text'], content['algo'])
    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)