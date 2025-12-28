from flask import Flask, render_template, request, redirect
from models import db, StudySession

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///study.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

@app.route("/")
def index():
    sessions = StudySession.query.all()
    total_hours = sum(s.duration for s in sessions)
    return render_template("index.html", sessions=sessions, total_hours=total_hours)

@app.route("/add", methods=["POST"])
def add():
    subject = request.form.get("subject")
    duration = float(request.form.get("duration"))
    date = request.form.get("date")

    session = StudySession(subject=subject, duration=duration, date=date)
    db.session.add(session)
    db.session.commit()

    return redirect("/")

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    session = StudySession.query.get(id)
    if session:
        db.session.delete(session)
        db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
