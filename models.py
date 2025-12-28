from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class StudySession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject = db.Column(db.String(100), nullable=False)
    duration = db.Column(db.Float, nullable=False)
    date = db.Column(db.String(10), nullable=False)
