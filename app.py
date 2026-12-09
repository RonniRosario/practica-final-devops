
import os
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>DevOps CI/CD - Hola Mundo</title>
        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #0f172a, #1e3a8a);
                color: white;
            }

            .container {
                text-align: center;
                padding: 45px 30px;
                max-width: 550px;
                width: 90%;
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 20px;
                box-shadow: 0 15px 40px rgba(0, 0, 0, 0.25);
            }

            h1 {
                font-size: 42px;
                margin-bottom: 12px;
            }

            p {
                color: #cbd5e1;
                font-size: 18px;
                line-height: 1.6;
            }

            .status {
                display: inline-block;
                margin-top: 20px;
                padding: 10px 18px;
                border-radius: 30px;
                background: #14532d;
                color: #bbf7d0;
                font-weight: bold;
            }

            footer {
                margin-top: 30px;
                color: #94a3b8;
                font-size: 13px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>¡Hola Mundo! 👋</h1>
            <p>Bienvenido a nuestra aplicación de demostración DevOps CI/CD.</p>
            <p>Esta aplicación fue desplegada utilizando Docker,
            GitHub Actions y Render.</p>
            <div class="status">✓ Aplicación funcionando correctamente</div>
            <footer>Proyecto de práctica final - ITLA</footer>
        </div>
    </body>
    </html>
    """)

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
