from flask import Flask, render_template

app = Flask(__name__)

# DB_USER = "admin"
# DB_PASSWORD = "SuperSecretPassword123!"

# def login(app_secret):
    # print("logging in with password")

@app.route('/')
def home():
    # app_secret = "ahjfnkil23==$3$"
    # API_KEY = "ahjfnkil23==$3$"
    # login(API_KEY)
    # login(app_secret)
    return render_template('index.html')