from flask import Flask, request, jsonify
import os
import random

app = Flask(__name__)

def genera_email():
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=12)) + '@gmail.com'

def genera_password():
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%', k=14))

@app.route('/')
def home():
    return jsonify({"status": "ok", "message": "Spaces0 API attiva"})

@app.route('/registra', methods=['POST'])
def registra():
    data = request.json
    ip = data.get('ip') if data else None
    print(f"📥 IP ricevuto: {ip}")
    
    # TODO: qui va la registrazione su Antautosurf con l'IP come proxy
    email = genera_email()
    password = genera_password()
    
    return jsonify({
        "email": email,
        "password": password,
        "stato": "ok",
        "ip_usato": ip
    })

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)