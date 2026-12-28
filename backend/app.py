from flask import Flask, send_from_directory
from config import FRONTEND
from models import scan
from routes.api import api

app = Flask(__name__, static_folder=str(FRONTEND), static_url_path="")
app.register_blueprint(api)
scan.init()

@app.get("/")
def home():
    return send_from_directory(FRONTEND, "index.html")

if __name__ == "__main__":
    app.run(port=5000)
