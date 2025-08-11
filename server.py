# server.py
from flask import Flask, request, jsonify
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from init_db import User, Base

DATABASE_URL = "postgresql://postgres:1234@localhost:5432/game_db"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

app = Flask(__name__)

@app.route("/users", methods=["GET"])
def get_users():
    session = Session()
    users = session.query(User).all()
    return jsonify([{"id": u.id, "name": u.name} for u in users])

@app.route("/users", methods=["POST"])
def create_user():
    session = Session()
    data = request.json
    new_user = User(name=data["name"])
    session.add(new_user)
    session.commit()
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True)
