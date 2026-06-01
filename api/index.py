import sys
import os

# 👇 THIS IS THE KEY FIX
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask
from dotenv import load_dotenv
from app.config import Config
from app.routes.voice import voice_bp

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)
app.register_blueprint(voice_bp)

if __name__ == "__main__":
    app.run(port=5000)
