import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, "..", ".env"))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "netmind-engineer-suite-key-92810")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{os.path.join(basedir, '..', 'instance', 'netmind.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(basedir, "..", "uploads")
    REPORT_FOLDER = os.path.join(basedir, "..", "reports")
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB limit for log/config uploads
    ALLOWED_EXTENSIONS = {"txt", "log", "cfg", "conf"}
