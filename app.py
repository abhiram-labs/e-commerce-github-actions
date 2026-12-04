from flask import Flask, render_template

app = Flask(__name__)

# DB_USER = "admin"
# DB_PASSWORD = "SuperSecretPassword123!"

@app.route('/')
def home():
    return render_template('index.html')