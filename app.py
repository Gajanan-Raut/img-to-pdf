from flask import Flask, render_template, request, send_file, redirect, url_for, flash
from PIL import Image
import io
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'secret-key'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB

ALLOWED_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff'}


def allowed_file(filename):
    _, ext = os.path.splitext(filename.lower())
    return ext in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/convert', methods=['POST'])
def convert():
    files = request.files.getlist('images')

    if not files or files[0].filename == '':
        flash('Please upload at least one image.')
        return redirect(url_for('index'))

    images = []
    for file in files:
        if not allowed_file(file.filename):
            flash(f"Invalid file type: {file.filename}")
            return redirect(url_for('index'))

        img = Image.open(file.stream).convert('RGB')
        images.append(img)

    pdf_bytes = io.BytesIO()
    images[0].save(pdf_bytes, format='PDF', save_all=True, append_images=images[1:])
    pdf_bytes.seek(0)

    return send_file(pdf_bytes, as_attachment=True, download_name='converted.pdf', mimetype='application/pdf')


if __name__ == '__main__':
    app.run(debug=True)
