from flask import Flask, render_template, request, redirect
from database import init_db, insert_url, get_long_url
import string, random

app = Flask(__name__)

def generate_short_code():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=6))

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        long_url = request.form['long_url']
        short_code = generate_short_code()
        insert_url(short_code, long_url)
        return render_template('success.html', short_code=short_code)
    return render_template('index.html')

@app.route('/<short_code>')
def redirect_short_url(short_code):
    long_url = get_long_url(short_code)
    if long_url:
        return redirect(long_url)
    return render_template('not_found.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
