from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///helpdesk.db"
app.config["SECRET_KEY"] = 'minhachavesupersecretaqueninguemvaidescobrir'

db = SQLAlchemy(app)