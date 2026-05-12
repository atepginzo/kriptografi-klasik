"""
Flask Routes untuk Aplikasi Kriptografi Klasik.
Semua route handler didefinisikan di sini.
Logic cipher didelegasikan ke modul crypto/.
"""
from datetime import datetime
from flask import Blueprint, render_template, request, session, redirect, url_for, jsonify

from app.crypto.caesar import process as caesar_process
from app.crypto.vigenere import process as vigenere_process
from app.crypto.affine import process as affine_process
from app.crypto.hill import process as hill_process
from app.crypto.playfair import process as playfair_process

main_bp = Blueprint('main', __name__)


def add_to_history(cipher_name, mode, input_text, key_display, output):
    """Tambahkan record ke history session."""
    if 'history' not in session:
        session['history'] = []

    history = session['history']
    record = {
        'id': len(history) + 1,
        'cipher': cipher_name,
        'mode': mode.capitalize(),
        'input': input_text[:100],  # Truncate for display
        'key': key_display,
        'output': output[:100],
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    }
    history.append(record)
    session['history'] = history  # Force session update


@main_bp.route('/')
def index():
    """Landing page."""
    ciphers = [
        {
            'name': 'Caesar Cipher',
            'slug': 'caesar',
            'icon': 'bi-arrow-repeat',
            'desc': 'Substitusi sederhana dengan pergeseran huruf sebanyak k posisi.',
            'formula': 'C = (P + k) mod 26',
        },
        {
            'name': 'Vigenère Cipher',
            'slug': 'vigenere',
            'icon': 'bi-puzzle',
            'desc': 'Substitusi polyalphabetic menggunakan keyword sebagai kunci.',
            'formula': 'C_i = (P_i + K_i) mod 26',
        },
        {
            'name': 'Affine Cipher',
            'slug': 'affine',
            'icon': 'bi-percent',
            'desc': 'Substitusi monoalphabetic dengan fungsi affine E(x) = (ax + b) mod 26.',
            'formula': 'C = (aP + b) mod 26',
        },
        {
            'name': 'Hill Cipher',
            'slug': 'hill',
            'icon': 'bi-grid-3x3',
            'desc': 'Cipher berbasis aljabar linear menggunakan perkalian matriks.',
            'formula': 'C = K × P mod 26',
        },
        {
            'name': 'Playfair Cipher',
            'slug': 'playfair',
            'icon': 'bi-table',
            'desc': 'Cipher digraph menggunakan matriks 5×5 yang dibangun dari keyword.',
            'formula': 'Matriks 5×5 + aturan digraph',
        },
    ]
    return render_template('index.html', ciphers=ciphers)


@main_bp.route('/caesar', methods=['GET', 'POST'])
def caesar():
    """Caesar Cipher page."""
    result = None
    form_data = {}
    if request.method == 'POST':
        text = request.form.get('text', '')
        shift = request.form.get('shift', '')
        mode = request.form.get('mode', 'encrypt')
        form_data = {'text': text, 'shift': shift, 'mode': mode}

        result = caesar_process(text, shift, mode)
        if 'error' not in result:
            add_to_history('Caesar Cipher', mode, text, result['key_display'], result['output'])

    return render_template('caesar.html', result=result, form_data=form_data)


@main_bp.route('/vigenere', methods=['GET', 'POST'])
def vigenere():
    """Vigenère Cipher page."""
    result = None
    form_data = {}
    if request.method == 'POST':
        text = request.form.get('text', '')
        keyword = request.form.get('keyword', '')
        mode = request.form.get('mode', 'encrypt')
        form_data = {'text': text, 'keyword': keyword, 'mode': mode}

        result = vigenere_process(text, keyword, mode)
        if 'error' not in result:
            add_to_history('Vigenère Cipher', mode, text, result['key_display'], result['output'])

    return render_template('vigenere.html', result=result, form_data=form_data)


@main_bp.route('/affine', methods=['GET', 'POST'])
def affine():
    """Affine Cipher page."""
    result = None
    form_data = {}
    if request.method == 'POST':
        text = request.form.get('text', '')
        a = request.form.get('a', '')
        b = request.form.get('b', '')
        mode = request.form.get('mode', 'encrypt')
        form_data = {'text': text, 'a': a, 'b': b, 'mode': mode}

        result = affine_process(text, a, b, mode)
        if 'error' not in result:
            add_to_history('Affine Cipher', mode, text, result['key_display'], result['output'])

    return render_template('affine.html', result=result, form_data=form_data)


@main_bp.route('/hill', methods=['GET', 'POST'])
def hill():
    """Hill Cipher page."""
    result = None
    form_data = {}
    if request.method == 'POST':
        text = request.form.get('text', '')
        mode = request.form.get('mode', 'encrypt')
        matrix_size = request.form.get('matrix_size', '2')

        n = int(matrix_size)
        matrix = []
        for i in range(n):
            row = []
            for j in range(n):
                val = request.form.get(f'matrix_{i}_{j}', '0')
                try:
                    row.append(int(val))
                except ValueError:
                    row.append(0)
            matrix.append(row)

        form_data = {'text': text, 'mode': mode, 'matrix_size': matrix_size, 'matrix': matrix}

        result = hill_process(text, matrix, mode)
        if 'error' not in result:
            add_to_history('Hill Cipher', mode, text, result['key_display'], result['output'])

    return render_template('hill.html', result=result, form_data=form_data)


@main_bp.route('/playfair', methods=['GET', 'POST'])
def playfair():
    """Playfair Cipher page."""
    result = None
    form_data = {}
    if request.method == 'POST':
        text = request.form.get('text', '')
        keyword = request.form.get('keyword', '')
        mode = request.form.get('mode', 'encrypt')
        form_data = {'text': text, 'keyword': keyword, 'mode': mode}

        result = playfair_process(text, keyword, mode)
        if 'error' not in result:
            add_to_history('Playfair Cipher', mode, text, result['key_display'], result['output'])

    return render_template('playfair.html', result=result, form_data=form_data)


@main_bp.route('/history')
def history():
    """Halaman riwayat."""
    history_data = session.get('history', [])
    return render_template('history.html', history=history_data)


@main_bp.route('/clear-history', methods=['POST'])
def clear_history():
    """Hapus riwayat."""
    session.pop('history', None)
    return redirect(url_for('main.history'))
