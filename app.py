from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import string
import secrets
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html') 

# Database Connection
def get_db_connection():
    conn = sqlite3.connect('database.db')
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS urls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,original_url TEXT NOT NULL, short_code TEXT NOT NULL UNIQUE, clicks INTEGER DEFAULT 0) ''')

    try:
        cursor.execute('''ALTER TABLE urls ADD COLUMN clicks INTEGER DEFAULT 0''')
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()
  
def generate_short_code(length=8):
    characters = string.ascii_letters + string.digits

    while True:
        short_code = ''.join(
            secrets.choice(characters) for _ in range(length)
        )

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            'SELECT id FROM urls WHERE short_code = ?',
            (short_code,)
        )
        result = cursor.fetchone()
        conn.close()

        if not result:
            return short_code


@app.route('/shorten', methods=['POST'])
def shorten_url():
    long_url = request.form['url']

    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if URL already exists
    cursor.execute(
        'SELECT short_code FROM urls WHERE original_url = ?',
        (long_url,)
    )
    existing_url = cursor.fetchone()

    if existing_url:
        short_code = existing_url[0]
        message = "This URL already exists!"
    else:
        short_code = generate_short_code()

        cursor.execute(
            'INSERT INTO urls (original_url, short_code) VALUES (?, ?)',
            (long_url, short_code)
        )

        conn.commit()
        message = "Your short URL is ready!"

    conn.close()

    short_url = request.url_root.rstrip('/') + '/' + short_code

    return render_template(
        'index.html',
        short_url=short_url,
        message=message
    )


@app.route('/<short_code>')
def redirect_to_url(short_code):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        'SELECT original_url FROM urls WHERE short_code = ?',
        (short_code,)
    )

    result = cursor.fetchone()

    if result:
        # Increment click count
        cursor.execute(
            'UPDATE urls SET clicks = clicks + 1 WHERE short_code = ?',
            (short_code,)
        )
        conn.commit()

    conn.close()

    if result:
        return redirect(result[0])
    else:
        return 'URL not found', 404


if __name__ == '__main__':
    init_db()
    app.run(debug=True)

   