from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "¡Hola mundo! Mi primer microservicio en Python está vivo."

if __name__ == '__main__':
    # Usamos el puerto que Render nos asigne o el 5000 por defecto
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)