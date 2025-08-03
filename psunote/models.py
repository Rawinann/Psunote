import flask_sqlalchemy
import sqlalchemy
from datetime import datetime

db = flask_sqlalchemy.SQLAlchemy()

note_tag_table = sqlalchemy.Table(
    "note_tag",
    db.metadata,
    sqlalchemy.Column("note_id", sqlalchemy.ForeignKey("notes.id"), primary_key=True),
    sqlalchemy.Column("tag_id", sqlalchemy.ForeignKey("tags.id"), primary_key=True),
)


class Note(db.Model):
    __tablename__ = "notes"
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    title = sqlalchemy.Column(sqlalchemy.String)
    description = sqlalchemy.Column(sqlalchemy.String)
    created_date = sqlalchemy.Column(sqlalchemy.DateTime, default=datetime.utcnow)
    updated_date = sqlalchemy.Column(
        sqlalchemy.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )
    tags = db.relationship(
        "Tag",
        secondary=note_tag_table,
        back_populates="notes",  # เพิ่มบรรทัดนี้
        lazy="selectin",
    )


class Tag(db.Model):
    __tablename__ = "tags"
    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True)
    name = sqlalchemy.Column(sqlalchemy.String, unique=True)
    notes = db.relationship(
        "Note",
        secondary=note_tag_table,
        back_populates="tags",  # เพิ่มบรรทัดนี้
        lazy="selectin",
    )


def init_app(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()