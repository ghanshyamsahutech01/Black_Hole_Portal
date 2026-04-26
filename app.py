import os
from flask import Flask, render_template, request, redirect, session, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'Ghanshyam_Sahu_Secret_Key' # To keep the session safe.

# --- New password set hear (Login) ---
CORRECT_USER = "Admin"
CORRECT_PASS = "1234"

# --- File upload settings ---
base_dir = os.path.dirname(os.path.abspath(__file__))
# Yaha mene file receive ke liye project folder me uploads ka path diya
UPLOAD_FOLDER = os.path.join(base_dir, 'uploads')
# Par agar aap termux use kar rahe he to is path ka use kare taki file downloads folder me uploads me aay
#UPLOAD_FOLDER = os.path.join(base_dir, '..', 'storage', 'downloads', 'Receive_by_portal')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# 1. Login root (login.html ke liye)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u = request.form.get('username')
        p = request.form.get('password')

        if u == CORRECT_USER and p == CORRECT_PASS:
            session['logged_in'] = True
            return redirect(url_for('index'))
        else:
            return "<h1>Wrong Password!</h1><a href='/login'>Back</a>"

    return render_template('login.html')

# 2. Home page (upload page)
@app.route('/')
def index():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('upload.html')

# 3. File upload logics
@app.route('/upload', methods=['POST'])
def upload_file():
    if not session.get('logged_in'): 
        return redirect(url_for('login'))

    if 'file' not in request.files:
        return "No file part"

    file = request.files['file']
    if file.filename == '':
        return "No selected file"

    if file:
        filename = secure_filename(file.filename)
        # File ko uploads folder me save karna
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        # Successful message ke liye screen
        return f"""
        <div style="text-align:center; font-family:sans-serif; margin-top:50px;">
            <h1 style="color:#1a73e8;">✅ Captured in Black Hole!</h1>
            <p>File: {filename}</p>
            <br>
            <a href="/" style="text-decoration:none; background:#1a73e8; color:white; padding:10px 20px; border-radius:5px;">Send More</a>
        </div>
        """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

