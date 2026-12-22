from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to my first Python web application!"

@app.route("/about")
def about():
    return "My name is Divya. I am learning Flask!"

