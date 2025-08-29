from flask import Flask, render_template, request, redirect, url_for, flash
import base64
import requests
from io import BytesIO

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for flashing messages

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    image = request.files.get('image')
    endpoint = request.form.get('endpoint')
    if not image or not endpoint:
        flash('Please provide both an image and an endpoint URL.', 'error')
        return redirect(url_for('index'))
    try:
        img_bytes = image.read()
        img_b64 = base64.b64encode(img_bytes).decode('utf-8')
        payload = {
            "requests": [
                {
                    "image": {
                        "content": img_b64
                    },
                    "features": [
                        {
                            "type": "TEXT_DETECTION"
                        }
                    ]
                }
            ]
        }
        resp = requests.post(endpoint, json=payload)
        feedback = f"Status: {resp.status_code}\nResponse: {resp.text}"
        flash(feedback, 'success')
    except Exception as e:
        flash(f'Error: {str(e)}', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
