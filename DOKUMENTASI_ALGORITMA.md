# Dokumentasi Teknis Algoritma Kriptografi Klasik

Dokumen ini menjelaskan cara kerja setiap algoritma yang diimplementasikan,
bagaimana proses enkripsi/dekripsi ditampilkan ke pengguna, dan bagian kode
yang paling kompleks.


## Dasar Umum

Semua cipher bekerja pada alfabet A-Z (26 huruf). Setiap huruf direpresentasikan
sebagai angka 0-25, di mana A=0, B=1, ..., Z=25. Operasi aritmetika dilakukan
dalam modulo 26.

Fungsi konversi dasar ada di `app/crypto/utils.py`:

```python
def char_to_num(c):
    return ord(c.upper()) - ord('A')

def num_to_char(n):
    return chr((n % 26) + ord('A'))
```

Setiap cipher menerima input teks dan kunci, lalu menghasilkan dictionary berisi:
- `output`: hasil akhir
- `normalized_input`: teks setelah dinormalisasi ke uppercase
- `steps`: daftar langkah perhitungan per huruf/blok
- `warnings`: peringatan jika ada karakter yang diubah/dihilangkan
- `formula`: rumus yang digunakan
- `extra`: data tambahan khusus cipher (matriks, key stream, dll)



## 1. Caesar Cipher

File: `app/crypto/caesar.py`

### Cara Kerja

Caesar Cipher menggeser setiap huruf sebanyak k posisi dalam alfabet.

```
Enkripsi:  C = (P + k) mod 26
Dekripsi:  P = (C - k) mod 26
```

Contoh dengan k=3: huruf A (0) menjadi D (3), H (7) menjadi K (10).

### Proses yang Ditampilkan

Untuk setiap huruf, aplikasi menampilkan:
- Huruf input dan nilai angkanya
- Rumus substitusi lengkap (misal: `(7 + 3) mod 26 = 10`)
- Huruf output

Karakter non-alfabet (spasi, angka, tanda baca) dipertahankan tanpa perubahan.
Pengguna mendapat peringatan jika ada karakter non-alfabet di input.

### Implementasi

Kode utama adalah loop sederhana. Setiap karakter dicek apakah alfabet atau bukan:

```python
for i, char in enumerate(normalized):
    if char.isalpha():
        p = char_to_num(char)
        if mode == 'encrypt':
            result = (p + shift) % 26
        else:
            result = (p - shift) % 26
        out_char = num_to_char(result)
```

Validasi memastikan shift berada di rentang 1-25.



## 2. Vigenere Cipher

File: `app/crypto/vigenere.py`

### Cara Kerja

Vigenere menggunakan keyword yang diulang sepanjang teks. Setiap huruf plaintext
digeser sesuai huruf keyword yang bersesuaian.

```
Enkripsi:  C_i = (P_i + K_i) mod 26
Dekripsi:  P_i = (C_i - K_i) mod 26
```

Contoh: plaintext ATTACK, keyword LEMON
- A(0)+L(11) = 11 = L
- T(19)+E(4) = 23 = X
- T(19)+M(12) = 5 = F
- ...

### Proses yang Ditampilkan

Selain langkah per huruf, aplikasi juga menampilkan key stream secara visual.
Key stream menunjukkan bagaimana keyword diulang dan dipasangkan dengan setiap
huruf plaintext. Setiap karakter ditampilkan dalam kotak kecil berwarna:
- Input: kotak netral
- Key: kotak dengan warna aksen
- Output: kotak hijau

### Bagian Kode yang Menarik

Pembangunan key stream perlu memperhitungkan bahwa karakter non-alfabet di
plaintext tidak mengonsumsi karakter keyword:

```python
alpha_only = ''.join(c for c in normalized if c.isalpha())
key_stream = ''
for i in range(len(alpha_only)):
    key_stream += keyword[i % len(keyword)]
```

Dengan kata lain, keyword hanya "maju" untuk huruf alfabet. Spasi dan simbol
dilewati. Ini berbeda dari implementasi naif yang memperlakukan semua karakter
sama.



## 3. Affine Cipher

File: `app/crypto/affine.py`

### Cara Kerja

Affine Cipher menggunakan fungsi linear dengan dua parameter: a (pengali) dan
b (penjumlah).

```
Enkripsi:  C = (a * P + b) mod 26
Dekripsi:  P = a_inv * (C - b) mod 26
```

Syarat: nilai a harus relatif prima dengan 26, artinya gcd(a, 26) = 1.
Nilai a yang valid: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25.

### Proses yang Ditampilkan

Setiap langkah menunjukkan perhitungan lengkap termasuk:
- Nilai raw sebelum modulo
- Hasil setelah modulo
- Untuk dekripsi: nilai a_inv yang digunakan

### Bagian Kode yang Menantang

Perhitungan invers modular menggunakan Extended Euclidean Algorithm.
Ini adalah bagian yang paling matematis dari seluruh proyek:

```python
def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x

def mod_inverse(a, m):
    if gcd(a, m) != 1:
        return None
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        return None
    return x % m
```

Fungsi ini bersifat rekursif. Dimulai dari kasus dasar (a=0), lalu membangun
kembali solusi persamaan ax + by = gcd(a, b) melalui setiap level rekursi.
Hasil akhir x diambil modulo m untuk mendapatkan invers yang positif.

Fungsi ini juga digunakan oleh Hill Cipher untuk menghitung invers matriks.



## 4. Hill Cipher

File: `app/crypto/hill.py`, `app/crypto/utils.py`

### Cara Kerja

Hill Cipher mengenkripsi teks dalam blok berukuran n (sesuai ukuran matriks kunci).
Setiap blok n huruf direpresentasikan sebagai vektor angka, lalu dikalikan dengan
matriks kunci.

```
Enkripsi:  C = K * P mod 26
Dekripsi:  P = K_inv * C mod 26
```

Matriks K harus invertible modulo 26, artinya determinan K harus relatif prima
dengan 26.

### Proses yang Ditampilkan

Aplikasi menampilkan:
1. Matriks kunci dalam tabel interaktif (hover untuk highlight)
2. Determinan dan nilai mod-nya
3. Matriks invers (jika dekripsi)
4. Detail perhitungan setiap blok:
   - Huruf blok dan nilai angkanya
   - Perkalian baris matriks x vektor blok
   - Hasil sebelum dan sesudah modulo
   - Huruf output

Jika panjang teks bukan kelipatan n, teks dipadding dengan huruf X.

### Bagian Kode yang Menantang

Ada dua bagian yang kompleks di cipher ini.

Yang pertama adalah perhitungan invers matriks 3x3 modulo 26. Langkahnya:
1. Hitung kofaktor setiap elemen (menggunakan minor 2x2)
2. Transpose kofaktor untuk mendapatkan adjugate
3. Kalikan adjugate dengan invers determinan (modulo 26)

```python
def matrix_mod_inverse_3x3(matrix, mod=26):
    det = determinant_3x3(matrix)
    det_mod = det % mod
    if gcd(det_mod, mod) != 1:
        return None, "Matriks tidak invertible."
    det_inv = mod_inverse(det_mod, mod)

    # Hitung kofaktor
    cofactors = []
    for i in range(3):
        row = []
        for j in range(3):
            minor = []
            for mi in range(3):
                if mi == i:
                    continue
                minor_row = []
                for mj in range(3):
                    if mj == j:
                        continue
                    minor_row.append(matrix[mi][mj])
                minor.append(minor_row)
            cofactor = ((-1) ** (i + j)) * determinant_2x2(minor)
            row.append(cofactor)
        cofactors.append(row)

    # Transpose -> adjugate
    adjugate = [[cofactors[j][i] for j in range(3)] for i in range(3)]

    # Kalikan dengan det_inv mod 26
    inverse = []
    for row in adjugate:
        inverse.append([(det_inv * val) % mod for val in row])

    return inverse, None
```

Proses ini melibatkan 4 langkah terpisah dan harus berjalan di aritmetika
modular. Setiap langkah bisa menghasilkan bilangan negatif yang perlu
dikonversi ke positif melalui operasi modulo.

Yang kedua adalah bagaimana matriks diinput oleh pengguna. Input matriks
menggunakan grid dinamis yang dibangun via JavaScript. Ukuran grid berubah
saat pengguna memilih 2x2 atau 3x3:

```javascript
function updateMatrixGrid() {
    var size = parseInt(document.getElementById('matrixSize').value);
    var grid = document.getElementById('matrixGrid');
    grid.innerHTML = '';
    grid.style.gridTemplateColumns = 'repeat(' + size + ', 1fr)';

    for (var i = 0; i < size; i++) {
        for (var j = 0; j < size; j++) {
            var input = document.createElement('input');
            input.type = 'number';
            input.name = 'matrix_' + i + '_' + j;
            grid.appendChild(input);
        }
    }
}
```

Di sisi server, nilai matriks dikumpulkan dari form fields bernama
`matrix_0_0`, `matrix_0_1`, dst, lalu disusun kembali menjadi list 2D.



## 5. Playfair Cipher

File: `app/crypto/playfair.py`

### Cara Kerja

Playfair menggunakan matriks 5x5 yang dibangun dari keyword. Teks diproses
dalam pasangan huruf (digraph). Ada tiga aturan substitusi berdasarkan posisi
pasangan huruf di matriks:

1. Baris sama: setiap huruf digeser satu kolom ke kanan (enkripsi) atau kiri (dekripsi)
2. Kolom sama: setiap huruf digeser satu baris ke bawah (enkripsi) atau atas (dekripsi)
3. Membentuk persegi: tukar kolom masing-masing huruf

Ketentuan tambahan:
- Huruf J digabung dengan I (matriks hanya 25 huruf)
- Jika sepasang huruf sama, sisipkan X di antaranya
- Jika teks ganjil, tambahkan X di akhir

### Proses yang Ditampilkan

Aplikasi menampilkan:
1. Matriks 5x5 dalam tabel interaktif (hover untuk highlight)
2. Keyword yang sudah dinormalisasi
3. Detail setiap pasangan:
   - Pasangan input
   - Posisi (baris, kolom) masing-masing huruf di matriks
   - Aturan yang diterapkan (baris sama/kolom sama/persegi)
   - Pasangan output

### Bagian Kode yang Menantang

Pembangunan matriks dari keyword harus memastikan tidak ada huruf duplikat
dan J dihilangkan:

```python
def generate_matrix(keyword):
    keyword = keyword.upper().replace('J', 'I')
    seen = set()
    matrix_chars = []

    for c in keyword:
        if c not in seen and c.isalpha():
            seen.add(c)
            matrix_chars.append(c)

    alphabet = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'  # tanpa J
    for c in alphabet:
        if c not in seen:
            seen.add(c)
            matrix_chars.append(c)

    matrix = [matrix_chars[i:i+5] for i in range(0, 25, 5)]
    return matrix
```

Persiapan pasangan huruf juga cukup tricky. Harus menangani kasus di mana
dua huruf berturutan sama (sisipkan X), dan kasus teks ganjil:

```python
def prepare_pairs(text):
    text = text.upper().replace('J', 'I')
    text = ''.join(c for c in text if c.isalpha())
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                pairs.append((a, 'X'))
                i += 1    # maju 1 saja, bukan 2
            else:
                pairs.append((a, b))
                i += 2
        else:
            pairs.append((a, 'X'))
            i += 1
    return pairs
```

Perhatikan bahwa saat huruf duplikat ditemukan, pointer hanya maju 1 posisi
(bukan 2). Huruf kedua dari pasangan duplikat menjadi huruf pertama di
pasangan berikutnya. Ini sering menjadi sumber bug di implementasi Playfair.



## Ringkasan Tingkat Kompleksitas

| Cipher   | Matematika  | Implementasi | Poin sulit utama                           |
| -------- | ----------- | ------------ | ------------------------------------------ |
| Caesar   | Rendah      | Rendah       | Handling karakter non-alfabet               |
| Vigenere | Rendah      | Sedang       | Key stream yang skip karakter non-alfabet   |
| Affine   | Sedang      | Sedang       | Extended Euclidean untuk invers modular     |
| Hill     | Tinggi      | Tinggi       | Invers matriks 3x3 modulo 26, input grid   |
| Playfair | Sedang      | Tinggi       | Logika prepare_pairs, 3 aturan substitusi  |
