# app.py - Con registrazione reale su Antautosurf
from flask import Flask, request, jsonify
import os
import random
import requests

app = Flask(__name__)

def genera_email():
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=12)) + '@gmail.com'

def genera_password():
    return ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%', k=14))

def registra_antautosurf(ip):
    """Registra account su Antautosurf usando l'IP come proxy"""
    
    email = genera_email()
    password = genera_password()
    
    proxies = {
        'http': f'http://{ip}',
        'https': f'http://{ip}'
    }
    
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    
    try:
        # 1. GET - Ottieni cookie
        session.get("https://antautosurf.com/", proxies=proxies, timeout=30)
        
        # 2. POST - Invia email
        session.post("https://antautosurf.com/", data={'bitcoinwallet': email}, proxies=proxies, timeout=30)
        
        # 3. POST - Imposta password
        session.post("https://antautosurf.com/", data={'password': password, 'passwordb': password}, proxies=proxies, timeout=30)
        
        # 4. POST - Login
        session.post("https://antautosurf.com/", data={'password': password}, proxies=proxies, timeout=30)
        
        return {'email': email, 'password': password, 'stato': 'ok'}
        
    except Exception as e:
        return {'stato': 'error', 'msg': str(e)}

@app.route('/')
def home():
    return jsonify({"status": "ok", "message": "Spaces0 API attiva"})

@app.route('/registra', methods=['POST'])
def registra():
    data = request.json
    ip = data.get('ip') if data else None
    print(f"📥 IP ricevuto: {ip}")
    
    # Registra su Antautosurf
    risultato = registra_antautosurf(ip)
    
    if risultato.get('stato') == 'ok':
        return jsonify({
            "email": risultato['email'],
            "password": risultato['password'],
            "stato": "ok",
            "ip_usato": ip
        })
    else:
        return jsonify({
            "stato": "fail",
            "msg": risultato.get('msg', 'Errore sconosciuto')
        })

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
