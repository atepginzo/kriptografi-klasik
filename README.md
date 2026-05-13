# Aplikasi Web Simulasi Kriptografi Klasik

Aplikasi web interaktif untuk simulasi lima algoritma kriptografi klasik.
Dibangun menggunakan Python Flask dengan antarmuka modern dan responsif.

Tugas 1 Kriptografi | Semester 6 | 2025/2026 Genap


## Fitur

- Caesar Cipher: substitusi dengan pergeseran huruf
- Vigenere Cipher: substitusi polyalphabetic dengan keyword
- Affine Cipher: fungsi affine E(x) = (ax + b) mod 26
- Hill Cipher: perkalian matriks modulo 26
- Playfair Cipher: cipher digraph dengan matriks 5x5
- Visualisasi proses perhitungan langkah demi langkah
- Mode gelap dan terang
- Riwayat operasi selama session
- Desain responsif (desktop, tablet, mobile)


## Tech Stack

| Layer     | Teknologi                                |
| --------- | ---------------------------------------- |
| Backend   | Python 3.12, Flask 3.1                   |
| Frontend  | HTML5, CSS3, JavaScript ES6              |
| Template  | Jinja2                                   |
| UI        | Bootstrap 5.3, Bootstrap Icons           |
| Font      | DM Sans, Playfair Display, IBM Plex Mono |
| Testing   | pytest                                   |


## Instalasi

Prasyarat: Python 3.10 atau lebih baru.

```bash
# clone repository
git clone https://github.com/username/kriptografi-klasik.git
cd kriptografi-klasik

# buat virtual environment
python -m venv venv

# aktifkan virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# install dependencies
pip install -r requirements.txt

# jalankan aplikasi
python run.py
```

Aplikasi berjalan di `http://localhost:5000`.


## Struktur Folder

```
kriptografi-klasik/
├── app/
│   ├── __init__.py          # app factory
│   ├── routes.py            # route handlers
│   ├── crypto/              # modul algoritma
│   │   ├── __init__.py
│   │   ├── utils.py
│   │   ├── caesar.py
│   │   ├── vigenere.py
│   │   ├── affine.py
│   │   ├── hill.py
│   │   └── playfair.py
│   ├── templates/           # halaman HTML
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── caesar.html
│   │   ├── vigenere.html
│   │   ├── affine.html
│   │   ├── hill.html
│   │   ├── playfair.html
│   │   ├── history.html
│   │   └── partials/
│   └── static/
│       ├── css/style.css
│       └── js/main.js
├── tests/
│   ├── test_caesar.py
│   ├── test_vigenere.py
│   ├── test_affine.py
│   ├── test_hill.py
│   └── test_playfair.py
├── run.py
├── requirements.txt
└── .gitignore
```


## Contoh Penggunaan

Caesar Cipher
- Input: HELLO, Shift: 3
- Output: KHOOR

Vigenere Cipher
- Input: ATTACKATDAWN, Keyword: LEMON
- Output: LXFOPVEFRNHR

Affine Cipher
- Input: AFFINECIPHER, a=5, b=8
- Output: IHHWVCSWFRCP


## Testing

```bash
# semua test
python -m pytest tests/ -v

# test spesifik
python -m pytest tests/test_caesar.py -v
```

Total: 46 test case, mencakup enkripsi, dekripsi, roundtrip, dan validasi input.


## Lisensi

Proyek ini dibuat untuk keperluan tugas kuliah.
