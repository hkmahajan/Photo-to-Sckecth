from flask import Flask, render_template, request, send_file, redirect
import os
from io import BytesIO
from utils.sketch import image_to_sketch_bytes

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files.get('photo')
        if not file:
            return redirect(request.url)
        filename = file.filename
        save_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(save_path)
        try:
            out_bytes = image_to_sketch_bytes(save_path)
        except Exception as e:
            return f"Error processing image: {e}", 400
        return send_file(BytesIO(out_bytes), mimetype='image/png', as_attachment=True, download_name='sketch.png')

    return render_template('index.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
