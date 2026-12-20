from app.models import Note
from app.repositories.base import NoteRepository
from app.schemas import NoteCreate

class NoteService:
    def __init__(self, note_repository: NoteRepository):
        self._note_repository = note_repository

    def create_note(self, data: NoteCreate) -> Note:
        return self._note_repository.add(Note(**data.model_dump()))
    
    def get_notes(self) -> list[Note]:
        return self._note_repository.get_all()
    