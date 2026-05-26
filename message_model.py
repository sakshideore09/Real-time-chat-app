from database.db import db


class Message(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100))

    message = db.Column(db.Text)