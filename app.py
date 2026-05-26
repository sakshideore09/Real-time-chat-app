from flask import Flask
from flask import render_template

from flask_socketio import SocketIO

from flask_cors import CORS

from config import SECRET_KEY
from config import SQLALCHEMY_DATABASE_URI
from config import SQLALCHEMY_TRACK_MODIFICATIONS

from database.db import db

from routes.auth_routes import auth_bp

from sockets.socket_events import register_socket_events


app = Flask(__name__)

app.config["SECRET_KEY"] = SECRET_KEY

app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS


CORS(app)

socketio = SocketIO(app, cors_allowed_origins="*")


db.init_app(app)

with app.app_context():

    db.create_all()


app.register_blueprint(auth_bp)

register_socket_events(socketio)


@app.route("/")
def home():

    return render_template("chat.html")


if __name__ == "__main__":

    socketio.run(app, debug=True)