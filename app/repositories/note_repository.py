from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.models import Note  

from app.repositories.base import NoteRepository


class SQLNoteRepository(NoteRepository):
    def __init__(self, db: Session):
        self.db = db

    def add(self, note: Note) -> Note:
        self.db.add(note)
        self.db.commit()
        self.db.refresh(note)
        return note

    def get_all(self):
        return self.db.query(Note).all()