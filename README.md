# 🔐 Aplikasi Web Simulasi Kriptografi Klasik

Aplikasi web interaktif dan edukatif untuk mensimulasikan lima algoritma kriptografi klasik. Dibangun menggunakan Python Flask dengan antarmuka modern dan responsif.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0+-green?logo=flask)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Fitur Utama

- 🔄 **Caesar Cipher** — Substitusi dengan pergeseran huruf
- 🔑 **Vigenère Cipher** — Substitusi polyalphabetic dengan keyword
- 📐 **Affine Cipher** — Fungsi affine E(x) = (ax + b) mod 26
- 🧮 **Hill Cipher** — Perkalian matriks modulo 26
- 📋 **Playfair Cipher** — Cipher digraph dengan matriks 5×5
- 📊 **Step-by-Step** — Visualisasi proses perhitungan langkah demi langkah
- 🌙 **Dark/Light Mode** — Toggle tema gelap dan terang
- 📜 **Riwayat** — Simpan dan lihat riwayat operasi
- 📱 **Responsif** — Mobile-friendly design

## 🛠️ Tech Stack

| Layer | Teknologi |
|-------|-----------|
| Backend | Python 3.10+, Flask 3.0 |
| Frontend | HTML5, CSS3, JavaScript ES6 |
| Template | Jinja2 |
| UI Framework | Bootstrap 5.3, Bootstrap Icons |
| Font | Inter, JetBrains Mono (Google Fonts) |

## 📸 Screenshot

> *Screenshot aplikasi akan ditambahkan setelah deployment.*

## 🚀 Cara Instalasi

### Prasyarat
- Python 3.10 atau lebih baru
- pip (Python package manager)

### Langkah Instalasi

```bash
# 1. Clone repository
git clone https://github.com/username/kriptografi-klasik.git
cd kriptografi-klasik

# 2. Buat virtual environment
python -m venv venv

# 3. Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Jalankan aplikasi
python run.py
```

Aplikasi akan berjalan di `http://localhost:5000`

## 📁 Struktur Folder

```
kriptografi-klasik/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── routes.py                # Route handlers
│   ├── crypto/                  # Crypto engine modules
│   │   ├── __init__.py
│   │   ├── caesar.py
│   │   ├── vigenere.py
│   │   ├── affine.py
│   │   ├── hill.py
│   │   ├── playfair.py
│   │   └── utils.py
│   ├── templates/               # Jinja2 templates
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── caesar.html
│   │   ├── vigenere.html
│   │   ├── affine.html
│   │   ├── hill.html
│   │   ├── playfair.html
│   │   ├── history.html
│   │   └── partials/
│   │       ├── navbar.html
│   │       ├── result_card.html
│   │       ├── step_viewer.html
│   │       └── error_alert.html
│   └── static/
│       ├── css/style.css
│       └── js/main.js
├── tests/                       # Unit tests
│   ├── test_caesar.py
│   ├── test_vigenere.py
│   ├── test_affine.py
│   ├── test_hill.py
│   └── test_playfair.py
├── run.py                       # Entry point
├── requirements.txt
├── README.md
└── .gitignore
```

## 📖 Contoh Penggunaan

### Caesar Cipher
- **Input:** HELLO, Shift: 3
- **Enkripsi:** KHOOR
- **Dekripsi:** HELLO

### Vigenère Cipher
- **Input:** ATTACKATDAWN, Keyword: LEMON
- **Enkripsi:** LXFOPVEFRNHR

### Affine Cipher
- **Input:** AFFINECIPHER, a=5, b=8
- **Enkripsi:** IHHWVCSWFRCP

## 🧪 Menjalankan Tests

```bash
# Jalankan semua test
python -m pytest tests/ -v

# Jalankan test spesifik
python -m pytest tests/test_caesar.py -v
```

## 🔗 Link

- **Demo Live:** *Coming soon*
- **Video Demo:** *Coming soon*
- **Repository:** *Coming soon*

## 👤 Author

Tugas Kuliah Kriptografi — 2026

---

<p align="center">
Built with ❤️ using Flask & Bootstrap 5
</p>
