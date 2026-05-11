"""
Aplikasi Web Simulasi Kriptografi Klasik
Entry point untuk menjalankan server Flask.
"""
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
