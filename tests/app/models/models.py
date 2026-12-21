import pytest
from sqlalchemy import inspect
from sqlalchemy.exc import IntegrityError

from app.models.models import Note

def test_note_table_name():
    assert Note.__tablename__ == "notes"

def test_note_table_columns():
    columns =  Note.__table__.columns

    assert "id" in columns
    assert "title" in columns
    assert "content" in columns
    assert "created_at" in columns

def test_note_title_type():
    column = Note.__table__.columns["title"]

    assert column.type.length == 100

def test_note_content_not_nullable():
    column = Note.__table__.columns["content"]
    assert column.nullable == False

def test_note_created_at_default():
    column = Note.__table__.columns["created_at"]
    assert column.server_default is not None

def test_create_note(db_session):
    note = Note(
        title="Python Testing",
        content="I am Developing FastAPI Project",
    )
    db_session.add(note)
    db_session.commit()
    db_session.refresh(note)

    assert note.id is not None
    assert note.title == "Python Testing"
    assert note.content == "I am Developing FastAPI Project"
    assert note.created_at is not None

def test_get_note(db_session):
    note = Note(
        title="Python Testing",
        content="I am Developing FastAPI Project",
    )

    db_session.add(note)
    db_session.commit()

    result = db_session.query(Note).filter(note.title == "Python Testing").first()
    assert result is not None
    assert result.id is not None
    assert result.content == "I am Developing FastAPI Project"


