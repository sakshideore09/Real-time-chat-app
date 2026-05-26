from flask_socketio import emit

from models.message_model import Message

from database.db import db


def register_socket_events(socketio):

    @socketio.on("send_message")
    def handle_send_message(data):

        username = data["username"]

        message = data["message"]

        new_message = Message(
            username=username,
            message=message
        )

        db.session.add(new_message)

        db.session.commit()

        emit(
            "receive_message",
            {
                "username": username,
                "message": message
            },
            broadcast=True
        )