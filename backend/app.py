from flask import Flask
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from config import Config
from extensions import db, bcrypt, jwt, migrate

from routes.auth import auth_bp
from routes.chatbot import chatbot_bp
from routes.mood import mood_bp
from routes.journal import journal_bp

#Important
from models.user import User
from models.chat import ChatHistory
from models.mood import MoodEntry
from models.journal import JournalEntry


app = Flask(__name__)

app.config.from_object(Config)
import os

print("=" * 50)
print("Current Working Directory:", os.getcwd())
print("DATABASE_URL from os.getenv():", os.getenv("DATABASE_URL"))
print("DATABASE_URI from app.config:", app.config.get("SQLALCHEMY_DATABASE_URI"))
print("=" * 50)

db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)
migrate.init_app(app, db)
app.register_blueprint(auth_bp)

CORS(
    app,
    resources={
        r"/api/.*": {
            "origins": [r"https://.*\.vercel\.app","http://localhost:5173"]
        }
    },

    methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"]
)

limiter = Limiter(
    key_func=get_remote_address,
    app=app,
    default_limits=[Config.RATE_LIMIT]
)

app.register_blueprint(chatbot_bp)
app.register_blueprint(mood_bp)
app.register_blueprint(journal_bp)

@app.route("/")
def home():
    return "Mental Health Chatbot Backend Running"


@app.route("/health")
def health():
    return {
        "status": "healthy"
    }


if __name__ == "__main__":
    app.run(debug=True)