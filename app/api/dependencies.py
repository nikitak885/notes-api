from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repositories import SQLNoteRepository
from app.repositories.note_repository import NoteRepository
from app.services.note_service import NoteService


def get_note_repository(db: Session = Depends(get_db)) -> NoteRepository:
    return SQLNoteRepository(db)


def get_note_service(
    repo: NoteRepository = Depends(get_note_repository),
) -> NoteService:
    return NoteService(repo)