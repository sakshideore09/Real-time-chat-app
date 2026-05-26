from flask import Blueprint, request, jsonify

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from models.user_model import User

from database.db import db


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.json

    username = data["username"]

    password = generate_password_hash(data["password"])

    user = User.query.filter_by(username=username).first()

    if user:

        return jsonify({"message": "User already exists"})

    new_user = User(username=username, password=password)

    db.session.add(new_user)

    db.session.commit()

    return jsonify({"message": "Registration successful"})


@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.json

    username = data["username"]

    password = data["password"]

    user = User.query.filter_by(username=username).first()

    if user and check_password_hash(user.password, password):

        return jsonify({"message": "Login successful"})

    return jsonify({"message": "Invalid credentials"})